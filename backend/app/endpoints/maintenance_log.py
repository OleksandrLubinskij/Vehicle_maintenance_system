from app.schemas import MaintainenceLogModel, MaintainenceLogUpdate
from fastapi import Depends, APIRouter
from api.v1.auth.dependencies import RoleChecker
from services.maintenance_logs.fabric_maintenance_log_service import get_maintenance_log_service
from services.maintenance_logs.maintenance_log_service import MaintenanceLogService

router = APIRouter()
allow_admin_only = RoleChecker(["Admin"])

# @router.get("/")
# async def read_all_maintenance_logs(maintenance_log_service: MaintenanceLogService = Depends(get_maintenance_log_service)):
#     maintenance_data = await maintenance_log_service.fetch_all()
#     return maintenance_data

@router.get("/")
async def read_car_maintenance_logs(car_id: int, 
                               maintenance_type: str | None = None,
                               sort_order: str | None = None, 
                               limit: int = 10,
                               offset: int = 0,
                               maintenance_log_service: MaintenanceLogService = Depends(get_maintenance_log_service)):
    return await maintenance_log_service.fetch_by_car_id(car_id=car_id,
                                                     maintenance_type=maintenance_type,
                                                     sort_order=sort_order,
                                                     limit=limit,
                                                     offset=offset)

@router.get("/{log_id}")
async def read_maintenance_log(log_id: int,
                               maintenance_log_service: MaintenanceLogService = Depends(get_maintenance_log_service)):
    result = await maintenance_log_service.fetch_by_id(log_id)
    return result

@router.post("/{car_id}", dependencies=[Depends(allow_admin_only)])
async def create_maintenance_log(car_id:int, 
                                 car_data: MaintainenceLogModel, 
                                 maintenance_log_service: MaintenanceLogService = Depends(get_maintenance_log_service)):
    await maintenance_log_service.register(car_id, car_data)
    

@router.patch("/{id}", dependencies=[Depends(allow_admin_only)])
async def edit_maintenance_log(id: int, 
                               car_new_data: MaintainenceLogUpdate, 
                               maintenance_log_service: MaintenanceLogService = Depends(get_maintenance_log_service)):
     await maintenance_log_service.update(id=id, new_data=car_new_data)

@router.delete("/{id}", dependencies=[Depends(allow_admin_only)])
async def delete_maintenance_log(id:int, 
                                 maintenance_log_service: MaintenanceLogService = Depends(get_maintenance_log_service)):
     await maintenance_log_service.remove(id)