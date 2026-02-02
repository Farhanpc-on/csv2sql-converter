import pandas as pd
import os

# Load CSV file
df = pd.read_csv("inv.csv")

# Filter specific InventoryCodes
df = df[df['InventoryCode'].isin([22017, 22018, 22019])]

# Full list of expected columns (from your schema)
full_column_list = [
    'InventoryCode', 'Description', 'Model', 'Barcode', 'InventoryType', 'UOM',
    'DepartmentCode', 'BrandCode', 'CategoryCode', 'Origin', 'Compatible', 'Remarks',
    'VendorCode', 'AllowExpireDate', 'PackageItem', 'MerchandiseCode', 'BinNo',
    'ReleaseDate', 'CustomerRequired', 'IMEI', 'Mobile', 'IMSI', 'SellingPrice',
    'AverageCost', 'FirstInQty', 'MidInQty', 'LastInQty', 'FirstInCost', 'MidInCost',
    'LastInCost', 'MinProfitPercent', 'MinProfitAmount', 'PromotionPrice',
    'PromotionFromDate', 'PromotionToDate', 'LastSalesDate', 'LastPurchaseDate',
    'LastCashBillNo', 'LastPurchaseInvoiceNo', 'MinimumQtyLevel', 'MaximumQtyLevel',
    'ReOrderLevel', 'SerialNoRequired', 'DistributionPrice', 'Chilled', 'ChilledPrice',
    'DiscountPriceCode', 'AllowMemberDiscount', 'AllowReward', 'CatalogueNo',
    'UnitCost', 'GTINCode', 'WareHouse', 'ChangeDescription', 'Weight',
    'LstStkTakQty', 'LstStkTakDate', 'InActive', 'InActiveDate', 'LstDmgStkTakQty',
    'LstDmgStkTakDate', 'RetailPrice', 'CreateUser', 'CreateDate', 'ModifyUser',
    'ModifyDate', 'ShortDescription', 'FreeItemStatus', 'SLPromotionStatus',
    'PackingCost', 'LastLogStkTakeQty', 'InventoryGroup', 'AllowMRP', 'MRP',
    'AllowBatchStock', 'AllowNegativeStock', 'AllowMultipleBin', 'InputTax',
    'OutputTax', 'AllowPaymodeCommision', 'AllowZeroPrice', 'NonTaxItem',
    'OnlineSales', 'IsFixedPrice', 'AllowMemberPrice', 'FreightCost', 'Discontinued',
    'DiscontinuedDate', 'PrintPOSRemarks', 'UserDefined1', 'UserDefined2',
    'UserDefined3', 'PurchaseableLocations', 'OpenItem', 'SalesmanRequired',
    'Webinfo', 'IsVoucherItem', 'IsAsset', 'ColorCode', 'SizeCode', 'IsWeighingScale',
    'IsGST', 'PurGSTType', 'SalesGSTType', 'POSGSTType', 'InventoryLimitQty'
]

# Prepare INSERT statements
sql_statements = []
for _, row in df.iterrows():
    values = []
    for col in full_column_list:
        val = row.get(col, None)
        if pd.isna(val) or col not in row:
            values.append("NULL")
        elif isinstance(val, (int, float)) and not isinstance(val, bool):
            values.append(str(val))
        elif isinstance(val, bool):
            values.append("1" if val else "0")
        else:
            safe_val = str(val).replace("'", "''")
            values.append(f"'{safe_val}'")
    columns = ', '.join(f'`{col}`' for col in full_column_list)
    vals = ', '.join(values)
    sql = f"INSERT INTO `tblInventory` ({columns}) VALUES ({vals});"
    sql_statements.append(sql)

# Save to file
with open("inventory_full_22017_22019.sql", "w", encoding="utf-8") as f:
    f.write("\n".join(sql_statements))

print("✅ Step 1 done: MySQL-style SQL created as inventory_full_22017_22019.sql")
