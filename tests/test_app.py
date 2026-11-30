from app import score
def test_suspicious():
 assert score("URGENT verify your password and send payment now")['score'] >= 55
def test_normal():
 assert score("See you at class tomorrow")['level'] == 'LOW'
