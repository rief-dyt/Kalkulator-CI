from src.main import main


def test_main_tanpa_argumen(capsys):
    assert main([]) == 1


def test_main_hasil_benar(capsys):
    assert main(["192.168.1.10/24"]) == 0
    out = capsys.readouterr().out
    assert "Network      : 192.168.1.0" in out
    assert "Broadcast    : 192.168.1.255" in out
    assert "Jumlah host  : 254" in out


def test_main_input_salah(capsys):
    assert main(["192.168.1.10"]) == 2
    assert "ERROR" in capsys.readouterr().out
