def test_input_output(monkeypatch, capsys):
    monkeypatch.setattr('builtins.input', lambda _: '5')
    miles = float(input("Enter miles: "))
    km = miles * 1.60934
    print("Kilometers:", km)

    captured = capsys.readouterr()
    assert "Kilometers: 8.0467" in captured.out