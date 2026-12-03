import os
import allure
import pytest
from playwright.sync_api import expect


@allure.epic("Тестирование UI")
@allure.feature("Отзывы")
@pytest.mark.ui
class TestReview:
    @allure.title("Оставление отзыва под фильмом")
    def test_review(self, login_page, movie_page, page):
        login_page.open()
        login_page.login(os.environ["CINESCOPE_EMAIL"], os.environ["CINESCOPE_PASSWORD"])
        expect(page).to_have_url(login_page.home_url, timeout=10000)
        movie_page.open()
        expect(page.locator('[data-qa-id="movie_review_input"]')).to_be_visible()

        review = "Тестовый отзыв"

        with page.expect_response(
            lambda response: response.request.method == "POST"
            and response.url.endswith("/movies/24351/reviews")
        ):
            movie_page.leave_review(review)

        page.reload()
        expect(page.get_by_text(review, exact=True)).to_be_visible()
