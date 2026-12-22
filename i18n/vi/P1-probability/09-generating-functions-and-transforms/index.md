---
title: Hàm sinh và các phép biến đổi
source: content/P1-probability/09-generating-functions-and-transforms/index.md
source_hash: "e01668ad"
translator: agent
reviewed_by: ""
---

Năm 1873, Francis Galton đặt một câu hỏi về họ của các gia đình [@watson1875]. Một người đàn ông có một số ngẫu nhiên con trai, và mỗi người con trai truyền lại họ. Những người con trai lại có con trai của riêng họ, với cùng phân phối và độc lập với nhau. Xác suất để dòng họ tuyệt tự là bao nhiêu? @fig:gf-branching-tree cho thấy năm thế hệ của một gia đình như vậy. Một số nhánh dừng lại sau một hoặc hai thế hệ, và họ chỉ còn tồn tại nếu ít nhất một nhánh kéo dài mãi mãi.

::: figure fig:gf-branching-tree {fig=p1-branching-tree width=1}
Cây gia đình của một quá trình phân nhánh với phân phối $p_0 = \frac14$, $p_1 = \frac14$, $p_2 = \frac12$ cho số con trai. Mỗi chấm là một người đàn ông, và các cạnh nối một người đàn ông với các con trai của ông. Các thế hệ $Z_0, Z_1, \ldots, Z_5$ có kích thước 1, 2, 3, 3, 4 và 6. Các nhánh dừng lại có màu xám; các nhánh đến được thế hệ 5 được tô màu nhấn.
:::

Kích thước của một thế hệ là một tổng của một số ngẫu nhiên các số hạng ngẫu nhiên, và phân phối của nó khó viết ra. Henry William Watson đã tìm ra một công cụ tốt hơn. Ông lưu phân phối của số con trai trong một hàm, $G(s) = p_0 + p_1 s + p_2 s^2 + \cdots$. Khi đó phân phối của thế hệ $n$ được lưu trong lần lặp thứ $n$, $G(G(\cdots G(s)))$, và xác suất tuyệt chủng là một điểm bất động của $G$. Chương này chứng minh cả hai sự kiện và đưa ra câu trả lời đầy đủ. Dòng họ tuyệt tự với xác suất 1 đúng khi trung bình một người đàn ông có nhiều nhất một con trai, trừ trường hợp mỗi người đàn ông có đúng một con trai.

Một hàm như vậy là một hàm sinh. Nó biến một phân phối thành một chuỗi lũy thừa, biến tổng của các biến độc lập thành tích, và biến các mômen thành đạo hàm. Với các biến nhận giá trị trong $\{0, 1, 2, \ldots\}$, ta dùng hàm sinh xác suất $\mathbb{E}[s^X]$. Với mọi biến thực, ta dùng hàm sinh mômen $\mathbb{E}[e^{tX}]$. Khi nó hữu hạn gần 0, nó xác định phân phối, và điều này cho những chứng minh ngắn nhất rằng tổng của các biến chuẩn độc lập là chuẩn và tổng của các biến Poisson độc lập là Poisson.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính hàm sinh xác suất của các phân phối rời rạc kinh điển, và lấy ra từ chúng các xác suất, kỳ vọng và phương sai;
- tìm phân phối của một tổng các biến độc lập, và của một tổng có số số hạng ngẫu nhiên, bằng tích và hợp của các hàm sinh;
- định nghĩa một quá trình phân nhánh, và tìm xác suất tuyệt chủng của nó như điểm bất động nhỏ nhất của một hàm sinh;
- tính các hàm sinh mômen, và lấy ra các mômen từ đạo hàm của chúng tại 0;
- dùng tính duy nhất của hàm sinh mômen để nhận ra phân phối của một tổng, và nhận biết các phân phối mà hàm sinh mômen vô hạn.

## Kiến thức cần có

Từ Chương 1, bạn cần tính liên tục của xác suất (@thm:continuity-of-probability). Từ Chương 3 và 4, bạn cần hàm khối xác suất, mật độ, kỳ vọng, các mômen và phương sai (@def:pmf, @def:density, @def:expectation-general, @def:moment, @prop:variance-formula). Từ Chương 5, bạn cần các phân phối rời rạc kinh điển (@sec:dl-table). Từ Chương 6, bạn cần các phân phối mũ, chuẩn và gamma, và từ Chương 7, bạn cần các biến ngẫu nhiên độc lập và kỳ vọng của một tích (@def:independent-random-variables, @thm:expectation-product-independent). Từ Chương 8, bạn cần đẳng thức Wald (@thm:wald-identity). Từ môn giải tích, bạn cần chuỗi lũy thừa, bán kính hội tụ và đạo hàm của chúng (@def:power-series, @def:radius-of-convergence, @thm:power-series-differentiable), tích của các chuỗi lũy thừa (@prop:ps-product), định lý giá trị trung gian (@thm:intermediate-value) và định lý giá trị trung bình (@thm:mean-value).
