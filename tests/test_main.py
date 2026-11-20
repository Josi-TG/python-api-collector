import json

from api_collector.services import process_posts, save_posts


SAMPLE_POSTS = [
    {"userId": 1, "id": 1, "title": "First post", "body": "First body"},
    {"userId": 2, "id": 2, "title": "Second post", "body": "Second body"},
    {"userId": 1, "id": 3, "title": "Third post", "body": "Third body"},
]


def test_process_posts_filters_by_user():
    result = process_posts(SAMPLE_POSTS, user_id=1)

    assert len(result) == 2
    assert all(post["userId"] == 1 for post in result)


def test_process_posts_returns_all_posts():
    result = process_posts(SAMPLE_POSTS)

    assert len(result) == 3


def test_process_posts_keeps_only_selected_fields():
    result = process_posts(SAMPLE_POSTS, user_id=1)

    assert set(result[0].keys()) == {"id", "userId", "title"}


def test_save_posts_creates_json_file(tmp_path):
    output_file = tmp_path / "posts.json"

    save_posts(SAMPLE_POSTS, output_file)

    assert output_file.exists()

    with output_file.open("r", encoding="utf-8") as file:
        saved_data = json.load(file)

    assert saved_data == SAMPLE_POSTS
