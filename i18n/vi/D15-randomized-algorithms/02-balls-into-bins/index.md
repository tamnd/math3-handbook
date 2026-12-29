---
title: "Bỏ bi vào hộp và sức mạnh của hai lựa chọn"
source: content/D15-randomized-algorithms/02-balls-into-bins/index.md
source_hash: "d9519eaa"
translator: agent
reviewed_by: ""
---

Bỏ ngẫu nhiên $n$ viên bi vào $n$ hộp. Tải trung bình là $1$, nhưng hộp đầy nhất chứa khoảng $\ln n/\ln\ln n$ viên bi. Nếu mỗi viên bi nhìn hai hộp ngẫu nhiên và đi vào hộp có ít bi hơn, thì hộp đầy nhất chỉ chứa khoảng $\ln\ln n/\ln 2$ viên bi. Chương này chứng minh cả hai điều đó. Trên đường đi, nó dựng các công cụ mà phần còn lại của cuốn sách dùng: cận Chernoff cho các tổng của các đồng xu có trung bình nhỏ, mẹo trung vị, xấp xỉ Poisson và quy nạp theo tầng. @fig:bins-growth so sánh hai bậc tăng này.

::: figure fig:bins-growth {fig=d15-bins-growth width=0.8}
Bậc $\ln n/\ln\ln n$ của tải lớn nhất với một lựa chọn (nét liền) và bậc $\ln\ln n/\ln 2$ với hai lựa chọn (nét đứt), theo $\log_{10} n$ với $n$ từ $18$ đến $10^{12}$. Các chấm đánh dấu $n = 10^3$, $10^6$ và $10^9$, với các giá trị $3.574$, $5.261$ và $6.837$ cho một lựa chọn, và $2.788$, $3.788$ và $4.373$ cho hai lựa chọn.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh cận Chernoff dạng nhân $\bigl(e^\delta/(1+\delta)^{1+\delta}\bigr)^{\mu}$ và các dạng đơn giản của nó, và chọn giữa cận này và cận Hoeffding;
- làm cho một ước lượng đáng tin với xác suất $1 - \delta$ bằng trung vị của $8\ln(1/\delta)$ bản sao;
- chứng minh rằng tải lớn nhất của $n$ viên bi trong $n$ hộp nhiều nhất là $3\ln n/\ln\ln n$ với xác suất ít nhất là $1 - \frac{1}{n}$, và ít nhất là $\ln n/\ln\ln n$ với xác suất ít nhất là $1 - \frac{1}{n}$ khi $n \ge 443$;
- thay các tải phụ thuộc nhau bằng các biến Poisson độc lập, với giá là một thừa số $e\sqrt{m}$, hoặc $2$ cho các biến cố đơn điệu;
- chặn số hộp rỗng và thời gian để mọi hộp đều có bi;
- chứng minh bằng quy nạp theo tầng rằng hai lựa chọn cho tải lớn nhất nhiều nhất là $\log_2\log_2 n + 8$ với xác suất $1 - o(1/n)$;
- phát biểu các kết quả của Azar, Broder, Karlin và Upfal, của Vöcking, và của Raab và Steger, mỗi kết quả cùng với các giả thiết của nó.

## Kiến thức cần có

Từ xác suất, bạn cần phần thứ nhất của cận Chernoff (@thm:chernoff-bound) và bất đẳng thức Hoeffding (@thm:hoeffding) của P1, Chương 10, các bất đẳng thức Markov (@thm:markov-inequality) và Chebyshev (@thm:chebyshev-inequality), và cận hợp (@thm:union-bound). Bạn cần [[poisson-distribution|phân phối Poisson]], định lý giới hạn của nó (@thm:poisson-limit) và tổng của các biến Poisson độc lập (@thm:jd-poisson-sum), cùng [[moment-generating-function|hàm sinh mômen]] của một tổng các biến độc lập (@thm:mgf-sum-independent). Từ D1, Chương 15, bạn cần bài toán ngày sinh (@prop:birthday) và bài toán người sưu tầm phiếu (@prop:coupon-collector). @sec:bins-empty dùng bất đẳng thức hiệu bị chặn của D4, Chương 7 (@thm:expo-bounded-differences). Các bảng băm với nối chuỗi (D12, Chương 4) cho ứng dụng chính của mô hình. Từ Chương 1, bạn chỉ cần ý tưởng về một [[randomized-algorithm|thuật toán ngẫu nhiên hóa]].
