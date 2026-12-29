*** Settings ***
Documentation    Synthetic order-total examples for practicing reusable Robot Framework keywords.
...              Run with: robot --outputdir results robot-automation/order_totals.robot

*** Test Cases ***
Single Item Order
    ${total}=    Calculate Order Total    1    120
    Should Be Equal As Integers    ${total}    120

Multiple Item Order
    ${total}=    Calculate Order Total    3    120
    Should Be Equal As Integers    ${total}    360

Empty Order
    ${total}=    Calculate Order Total    0    120
    Should Be Equal As Integers    ${total}    0

*** Keywords ***
Calculate Order Total
    [Arguments]    ${quantity}    ${unit_price}
    ${quantity}=    Convert To Integer    ${quantity}
    ${unit_price}=    Convert To Integer    ${unit_price}
    ${total}=    Evaluate    $quantity * $unit_price
    RETURN    ${total}
