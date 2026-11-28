from employee import employee_details

def test_employee_details():
    result = employee_details("Channamma", 30, 28)

    expected = ("Name: Channamma\n"
                "Total working days: 30\n"
                "Number of days attended: 28")

    assert result == expected