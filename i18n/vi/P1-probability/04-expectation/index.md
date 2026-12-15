---
title: Kỳ vọng
source: content/P1-probability/04-expectation/index.md
source_hash: "de4689eb"
translator: agent
reviewed_by: ""
---

Một người bạn mời bạn chơi một trò chơi. Bạn gieo một con xúc xắc cân đối, và người bạn trả cho bạn số euro bằng số chấm trên mặt xúc xắc. Bạn nên trả bao nhiêu để được chơi một ván? Nếu chơi nhiều lần, mỗi mặt xuất hiện khoảng một lần trong sáu lần. Vậy trong 600 ván, bạn thắng khoảng $100 \cdot (1 + 2 + 3 + 4 + 5 + 6) = 2100$ euro, tức là 3.5 euro mỗi ván. Giá 3.5 euro là công bằng: về lâu dài, không bên nào thắng. Christiaan Huygens đã tính những giá công bằng như vậy năm 1657, trong cuốn sách in đầu tiên về xác suất [@huygens1657].

Số 3.5 là kỳ vọng của tiền thắng. Nó là trung bình có trọng số của các giá trị có thể có, với trọng số là các xác suất. @fig:exp-balance biểu diễn nó như một điểm cân bằng. Đặt một quả cân có khối lượng $p(x)$ tại mỗi giá trị $x$ trên một thanh nhẹ. Thanh cân bằng trên một điểm tựa đặt tại kỳ vọng, và không cân bằng ở bất kỳ chỗ nào khác.

::: figure fig:exp-balance {fig=p1-expectation-balance width=1}
Giá trị trung bình như một điểm cân bằng. (a) Một con xúc xắc cân đối: sáu quả cân như nhau cân bằng tại 3.5. (b) Một con xúc xắc lệch với các trọng số 0.05, 0.05, 0.1, 0.1, 0.2, 0.5 trên các mặt 1 đến 6 cân bằng tại 4.85. Hình tam giác đánh dấu điểm tựa.
:::

Con xúc xắc có sáu giá trị, và giá trị trung bình là một tổng hữu hạn. Phần lớn các đại lượng ngẫu nhiên đáng quan tâm không đơn giản như vậy. Số lần tung đến khi ra mặt ngửa đầu tiên có thể là một số nguyên dương bất kỳ, nên kỳ vọng của nó là một chuỗi. Thời gian chờ xe buýt có mật độ, nên kỳ vọng của nó là một tích phân. Có những đại lượng ngẫu nhiên không có kỳ vọng: chuỗi hoặc tích phân phân kỳ. Một trò chơi từ năm 1738, trò chơi St Petersburg, có kỳ vọng vô hạn, và nó đã làm bối rối những nhà toán học giỏi nhất thời đó [@bernoulli1738].

Chương này định nghĩa kỳ vọng trong hai trường hợp ta tính được: như một tổng với biến ngẫu nhiên rời rạc, và như một tích phân với biến ngẫu nhiên có mật độ. Chương nêu định nghĩa tổng quát, áp dụng cho mọi biến ngẫu nhiên, và phát biểu rằng nó trùng với cả hai định nghĩa kia. Sau đó chương chứng minh các quy tắc làm cho kỳ vọng trở nên hữu ích. Kỳ vọng là tuyến tính, và kỳ vọng của $g(X)$ có thể tính từ phân phối của $X$. Phương sai đo độ phân tán quanh giá trị trung bình. Các bất đẳng thức Markov và Chebyshev biến một giá trị trung bình và một phương sai thành các cận cho xác suất. Bất đẳng thức Jensen so sánh $g(\mathbb{E}[X])$ với $\mathbb{E}[g(X)]$ cho một hàm lồi $g$. Cuối chương, công thức đuôi tính kỳ vọng từ hàm phân phối, và nó giải thích trò chơi St Petersburg.

## Mục tiêu

Sau chương này, bạn có thể:

- tính kỳ vọng của một biến ngẫu nhiên rời rạc như một tổng, và xét xem kỳ vọng có tồn tại không bằng sự hội tụ tuyệt đối;
- tính kỳ vọng của một biến ngẫu nhiên có mật độ như một tích phân, và chứng minh rằng phân phối Cauchy không có giá trị trung bình;
- giải thích định nghĩa tổng quát của kỳ vọng bằng xấp xỉ từ dưới lên, và ý nghĩa của “khả tích”;
- dùng tính tuyến tính và luật của nhà thống kê vô thức, kể cả với các hàm chỉ thị;
- tính phương sai, độ lệch chuẩn và mômen, và dùng $\operatorname{Var}(X) = \mathbb{E}[X^2] - \mathbb{E}[X]^2$;
- chứng minh và sử dụng các bất đẳng thức Markov, Chebyshev và Jensen;
- tính kỳ vọng của các biến không âm từ đuôi của chúng, và giải thích trò chơi St Petersburg.

## Kiến thức cần có

Từ Chương 3, bạn cần biến ngẫu nhiên, phân phối, hàm phân phối, hàm khối xác suất và mật độ (@def:random-variable, @def:distribution-function, @def:pmf, @def:density). Từ Chương 1, bạn cần các tiên đề và tính liên tục của xác suất (@thm:continuity-of-probability). Từ giáo trình giải tích, bạn cần chuỗi và sự hội tụ tuyệt đối (@def:absolute-convergence, @prop:ser-rearrange-absolute), tích phân Riemann và tích phân suy rộng (N1, Chương 10 đến 12), và hàm lồi (@def:convex-function).
