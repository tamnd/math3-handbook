---
title: "Các phương pháp gradient ngẫu nhiên"
source: content/C4-optimization/11-stochastic-gradient/index.md
source_hash: "db4a823e"
translator: agent
reviewed_by: ""
---

Hãy khớp mười hệ số với $1000$ hàng dữ liệu bằng bình phương tối thiểu. Hàm cần cực tiểu là trung bình của $1000$ số hạng, mỗi hàng một số hạng, và phương pháp hạ gradient của Chương 6 tính gradient của tất cả các số hạng đó ở mỗi bước. Thay vào đó, hãy lấy ngẫu nhiên một hàng và bước theo gradient của số hạng ứng với hàng đó, với một phần nghìn chi phí.

@fig:sgd-opening so sánh hai phương pháp trên một bài toán có $1000$ hàng và $10$ ẩn, với cùng một lượng công việc. Sau một lượt qua dữ liệu, phương pháp hạ gradient đã thực hiện một bước và khoảng cách giá trị $f(x) - f^*$ của nó là $0.156$. Phương pháp dùng các hàng ngẫu nhiên đã thực hiện $1000$ bước và khoảng cách giá trị của nó là $0.0042$, nhỏ hơn gần bốn mươi lần. Sau đó phương pháp ngẫu nhiên ngừng cải thiện, và sau khoảng $25$ lượt thì phương pháp hạ gradient xuống dưới nó.

::: figure fig:sgd-opening {fig=c4-sgd-opening width=1}
Khoảng cách giá trị $f(x) - f^*$ của phương pháp hạ gradient và của phương pháp hạ gradient ngẫu nhiên trên một bài toán bình phương tối thiểu có $1000$ hàng và $10$ ẩn, theo số lượt qua các hàng. Phương pháp hạ gradient với bước $1/L$ thực hiện một bước trong mỗi lượt, và khoảng cách giá trị của nó xuống dưới $10^{-3}$ sau $25$ lượt. Phương pháp hạ gradient ngẫu nhiên với bước $0.1$ thực hiện $1000$ bước trong mỗi lượt. Khoảng cách giá trị của nó là $4.2 \cdot 10^{-3}$ sau một lượt, rồi sau đó dao động lên xuống giữa $2.6 \cdot 10^{-4}$ và $6.5 \cdot 10^{-3}$.
:::

Gradient ngẫu nhiên đúng theo trung bình, nên phương pháp tiến nhanh khi còn ở xa điểm cực tiểu. Gần điểm cực tiểu, nhiễu của nó lớn ngang gradient, và phương pháp dừng lại ở một mức do bước của nó quyết định. Các bước nhỏ hơn, các mẫu lớn hơn, việc lấy trung bình các điểm lặp và các gradient đã hiệu chỉnh, mỗi cách đều hạ mức đó xuống, với những chi phí khác nhau.

Từ @sec:sgd-finite-sums đến @sec:sgd-rates thiết lập phương pháp và chứng minh các tốc độ của nó. Từ @sec:sgd-minibatch đến @sec:sgd-adaptive giảm nhiễu của nó hoặc làm cho các bước của nó thích nghi, và một mục Liên hệ nối chương này với các kỳ vọng của P1.

Các chương trình nằm trong `examples/C4/stochastic/`. Mỗi hình được vẽ bởi một chương trình trong `figs/C4/`, chương trình này kiểm tra các con số của hình.

## Mục tiêu

Sau chương này bạn có thể:

- viết một bài toán khớp dữ liệu dưới dạng một tổng hữu hạn với một gradient ngẫu nhiên không chệch;
- chạy phương pháp hạ gradient ngẫu nhiên, và giải thích hai giai đoạn và mức nhiễu nền của nó bằng các công thức chính xác cho trung bình của $n$ số;
- chứng minh các tốc độ $RG/\sqrt{k}$ cho các hàm lồi và $G^2/(\mu^2 k)$ cho các hàm lồi mạnh, và mức nền của một cỡ bước hằng;
- chọn cỡ lô và một lịch cỡ bước, và dùng cách lấy trung bình các điểm lặp;
- chạy SVRG, chứng minh rằng nhiễu của nó triệt tiêu tại điểm cực tiểu, và so sánh chi phí của nó với phương pháp hạ gradient;
- phát biểu những gì đã được chứng minh cho AdaGrad và Adam và những gì chưa.

## Kiến thức cần có

Bạn cần Chương 2: các hàm lồi với điều kiện bậc nhất (@eq:cvxf-first-order) và bất đẳng thức Jensen (@eq:cvxf-jensen), các hàm L-trơn và lồi mạnh (@def:cvxf-l-smooth, @def:cvxf-strongly-convex) với các cận của chúng (@eq:cvxf-descent, @eq:cvxf-strong-lower, @eq:cvxf-sufficient-decrease), và phép kiểm tra bằng ma trận Hesse (@prop:cvxf-hessian-bounds). Bạn cần Chương 6: phương pháp hạ gradient và các tốc độ của nó (@thm:gdes-convex-rate, @thm:gdes-strong-rate). Chương 7 cung cấp phương pháp quả cầu nặng (@def:nest-heavy-ball), và Chương 10 cung cấp phương pháp dưới gradient với tốc độ của nó (@thm:prox-subgradient-rate), và chương này lặp lại chứng minh của nó với các kỳ vọng. Từ S21 bạn cần [[expected-value|giá trị kỳ vọng]] của một [[random-variable-school|biến ngẫu nhiên]], [[linearity-of-expectation|tính tuyến tính của kỳ vọng]] (@thm:rvr-linearity) và [[variance-school|phương sai]] với các quy tắc của nó (@thm:rvr-shortcut, @prop:rvr-var-linear, @thm:rvr-independent).
