# import pytest
from project import save_words_history
from project import show_history
from project import get_api
from project import get_data
import os

def test_get_api():
    result = get_api("happy")
    assert isinstance(result,list)
    assert "meanings" in result[0]

def test_inavlid_get_api():
    result = get_api("asdfgh")
    assert result in ['yes','no']

def test_save_words_history(tmp_path):
        # temporary path
    temporary_file = tmp_path/"history.txt"
        # changes working directory to temporay path (tmp_path)
        # tmp_path = built in function fpr craeting a temporary file
    os.chdir(tmp_path)
    save_words_history('python testing')
    with open(temporary_file) as file:
        content = file.read()

    assert "python testing" in content


def test_show_history_insufficient_word(tmp_path):
    history_file = tmp_path/"history.txt"
    with open(history_file,"w") as fw:
        fw.writelines("apple\n")
        os.chdir(tmp_path)
    result = show_history()
    # assert not a suffiecint word to show
    assert not result


def test_get_data():
    content = get_api("hello")
    assert isinstance(content,list)
    get_data(content)

