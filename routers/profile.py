from beanie import PydanticObjectId
from fastapi import APIRouter, Depends, HTTPException, status

from models import InvestmentItem, User
from schemas import UserProfileDto
from security import get_current_user_id

router = APIRouter(prefix="/api/profile", tags=["profile"])


async def _get_user(user_id: PydanticObjectId) -> User:
    user = await User.find_one(User.id == user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    return user


def _to_profile(user: User) -> UserProfileDto:
    return UserProfileDto(
        company=user.company or "",
        annual_salary=user.annual_salary,
        ongoing_investments=[
            {"name": item.name, "monthly_amount": item.monthly_amount}
            for item in (user.ongoing_investments or [])
        ],
    )


@router.get("", response_model=UserProfileDto)
async def get_profile(
    user_id: PydanticObjectId = Depends(get_current_user_id),
) -> UserProfileDto:
    return _to_profile(await _get_user(user_id))


@router.put("", response_model=UserProfileDto)
async def update_profile(
    profile: UserProfileDto,
    user_id: PydanticObjectId = Depends(get_current_user_id),
) -> UserProfileDto:
    user = await _get_user(user_id)
    user.company = profile.company
    user.annual_salary = profile.annual_salary
    user.ongoing_investments = [
        InvestmentItem(name=item.name, monthly_amount=item.monthly_amount)
        for item in profile.ongoing_investments
    ]
    await user.save()
    return _to_profile(user)
