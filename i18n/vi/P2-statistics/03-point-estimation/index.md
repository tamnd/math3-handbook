---
title: "Ước lượng điểm: độ chệch, phương sai và tính vững"
source: content/P2-statistics/03-point-estimation/index.md
source_hash: "e7064985"
translator: agent
reviewed_by: ""
---

Ana tung một đồng xu bị cong 10 lần và được 3 lần ngửa. Phỏng đoán tốt nhất của cô về xác suất $p$ ra mặt ngửa là gì? Tỉ số $\frac{3}{10}$ là câu trả lời đầu tiên. Quy tắc của Laplace thêm một lần ngửa và một lần sấp và cho $\frac{4}{12}$. Một quy tắc thứ ba cho $\frac{3 + \sqrt{10}/2}{10 + \sqrt{10}} \approx 0.348$. Mỗi quy tắc là một hàm của dữ liệu, và mỗi quy tắc đều mắc sai số, vì dữ liệu là ngẫu nhiên. @fig:pest-opening biểu diễn sai số bình phương trung bình của mỗi quy tắc như một hàm của $p$ thật. Tỉ số tốt nhất khi $p$ gần 0 hoặc 1. Quy tắc thứ ba tốt nhất khi $p$ gần $\frac12$. Không có quy tắc nào tốt nhất với mọi $p$.

::: figure fig:pest-opening {fig=p2-pest-opening width=1}
Sai số bình phương trung bình của ba ước lượng của $p$ từ $X$ lần ngửa trong $n = 10$ lần tung, theo $p$ thật. Trục đứng biểu diễn 100 lần sai số. Các đường cong cắt nhau: mỗi ước lượng là ước lượng tốt nhất với một số giá trị của $p$.
:::

Chương này làm chính xác câu hỏi “một ước lượng tốt đến mức nào?”. Chương bắt đầu với các mô hình thống kê: một họ các phân phối, mỗi phân phối ứng với một giá trị của một tham số. Một ước lượng là một hàm của dữ liệu mà ta dùng để đoán tham số. Độ chệch của nó là sai số trung bình của nó, và sai số bình phương trung bình của nó là bình phương độ chệch cộng với phương sai của nó. Hai số hạng này thường kéo về hai hướng ngược nhau. Một ước lượng vững hội tụ về giá trị thật khi mẫu lớn lên, và phương pháp mômen cho những ước lượng như vậy trong nhiều mô hình.

Nửa sau của chương hỏi phần nào của dữ liệu là quan trọng. Một thống kê đủ giữ toàn bộ thông tin về tham số, và định lý phân tích nhân tử tìm ra một thống kê như vậy. Định lý của Rao và Blackwell cải thiện một ước lượng bằng cách lấy điều kiện của nó theo một thống kê đủ, và định lý của Lehmann và Scheffé cho biết khi nào kết quả là ước lượng không chệch tốt nhất. Mục cuối cùng so sánh các ước lượng có đường cong sai số cắt nhau, như trung bình và trung vị.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một mô hình thống kê cho một cách lấy mẫu, và quyết định nó có khả định hay không;
- tính độ chệch, phương sai và sai số bình phương trung bình của một ước lượng, và so sánh $S^2$ với phương sai có số chia $n$;
- chứng minh một ước lượng là vững từ sai số bình phương trung bình của nó hoặc từ luật số lớn;
- tìm các ước lượng bằng phương pháp mômen, và chứng minh chúng vững;
- tìm một thống kê đủ bằng định lý phân tích nhân tử, và viết một mô hình dưới dạng một họ mũ;
- cải thiện một ước lượng không chệch bằng định lý của Rao và Blackwell, và tìm một ước lượng không chệch phương sai nhỏ nhất bằng một thống kê đủ đầy đủ;
- ước lượng độ chệch, phương sai và sai số bình phương trung bình của một ước lượng bằng mô phỏng, trong Go.

## Kiến thức cần có

Từ P1, Chương 4, bạn cần kỳ vọng và phương sai (@thm:linearity-expectation, @prop:variance-formula), bất đẳng thức Chebyshev (@thm:chebyshev-inequality) và bất đẳng thức Jensen (@thm:jensen). Từ P1, Chương 5 và 6, bạn cần các phân phối cổ điển (@def:bernoulli, @def:poisson, @def:hypergeometric, @def:normal-law, @def:exponential-law, @def:uniform-law, @def:gamma-law, @thm:gamma-mean-variance). Từ P1, Chương 7, bạn cần tính độc lập và phương sai của một tổng (@def:independent-random-variables, @thm:variance-of-sum). Từ P1, Chương 8, bạn cần kỳ vọng có điều kiện, quy tắc tháp và công thức phương sai có điều kiện (@def:conditional-expectation, @thm:tower-rule, @thm:total-variance). Từ P1, Chương 9 đến 11, bạn cần hàm sinh mômen (@thm:mgf-moments), các luật số lớn (@thm:weak-law, @thm:strong-law) và chặn Berry-Esseen (@prop:berry-esseen). Từ Chương 1, bạn cần các mẫu độc lập cùng phân phối và phương sai mẫu $S^2$ (@def:desc-iid-sample, @def:desc-sample-variance), và từ Chương 2, khái niệm thống kê và phân phối mẫu của nó.
