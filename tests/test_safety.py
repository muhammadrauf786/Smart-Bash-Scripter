import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from safety_checker import check_safety

def test_safety_safe():
    script = "#!/bin/bash\necho 'Hello World'\nls -l"
    warnings = check_safety(script)
    assert len(warnings) == 0

def test_safety_dangerous_rm():
    script = "#!/bin/bash\nrm -rf /tmp/test"
    warnings = check_safety(script)
    assert len(warnings) == 1
    assert "rm -r" in warnings[0]

def test_safety_dangerous_dd():
    script = "#!/bin/bash\ndd if=/dev/zero of=/dev/sda"
    warnings = check_safety(script)
    assert len(warnings) >= 1
    assert "dd" in warnings[0]
