---
title: Số học dấu phẩy động và tính ổn định ngược
source: content/C3-numerical-linear-algebra/02-backward-stability/index.md
source_hash: "7c4c332a"
translator: agent
reviewed_by: ""
---

Bốn số gần $10^8$ có phương sai 30. Một công thức tính nó trong độ chính xác kép ra 30, một công thức khác ra $29.33$, và sau khi dời dữ liệu tới $10^9$, công thức thứ hai cho một phương sai âm. Cả hai công thức đều đúng trong số học chính xác. Sự khác nhau nằm ở các sai số làm tròn mà mỗi công thức tạo ra và ở cách các sai số đó gặp dữ liệu. Chương này cho bạn các công cụ để phân biệt những thuật toán như vậy trước khi chúng chạy.

Công cụ chính là phân tích sai số ngược. Thay vì theo mỗi sai số làm tròn đi xuôi tới kết quả, nó hỏi kết quả tính được là chính xác với dữ liệu nào. Nếu dữ liệu đó gần dữ liệu đã cho, thuật toán là ổn định ngược, và sai số thuận không quá số điều kiện của Chương 1 nhân sai số ngược, như @fig:bks-backward-forward cho thấy. Theo cách này, chương chứng minh các cận sai số cho tích trong, tích ma trận và hệ tam giác. Nó tìm sai số ngược của một nghiệm xấp xỉ của $Ax = b$ theo hai thước đo, theo chuẩn và theo thành phần. Sau đó nó chuyển sang các định dạng của phần cứng hiện đại: độ chính xác nửa, bfloat16, làm tròn ngẫu nhiên và độ chính xác hỗn hợp.

::: figure fig:bks-backward-forward {fig=c3-bks-backward-forward width=0.9}
Dữ liệu $x$ và các kết quả $y = f(x)$. Thuật toán đưa $x$ tới $\hat{y}$. Khi $\hat{y} = f(x + \Delta x)$ với một $\Delta x$ nhỏ, thuật toán là ổn định ngược, và sai số thuận $\lVert \hat{y} - y \rVert$ không quá khoảng số điều kiện nhân sai số ngược.
:::

Các chương trình nằm trong `examples/C3/fpa/`, và mỗi hình được vẽ bởi một chương trình trong `figs/C3/`, chương trình này kiểm tra các số liệu của hình.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích vì sao hai công thức cho cùng một đại lượng có thể khác nhau nhiều chữ số, và dùng phép cập nhật Welford cho phương sai;
- cho $u$, miền giá trị và số chuẩn nhỏ nhất của độ chính xác kép, đơn, nửa và bfloat16, và làm tròn bằng tay một số về một định dạng;
- chứng minh và dùng các quy tắc cho $\gamma_n$;
- chặn sai số của một tích trong theo mọi thứ tự lấy tổng, và của một tích ma trận theo từng phần tử;
- định nghĩa tính ổn định thuận, ngược và hỗn hợp, và suy ra một cận sai số thuận từ một cận sai số ngược;
- chứng minh rằng tích ngoài là ổn định thuận nhưng không ổn định ngược;
- tính sai số ngược theo chuẩn và sai số ngược theo thành phần của một nghiệm xấp xỉ của $Ax = b$, và chứng minh các công thức của Rigal và Gaches và của Oettli và Prager;
- chặn sai số thuận của phép thế bằng số điều kiện theo thành phần;
- tính một cận sai số chạy cùng phép tính, phát biểu cận xác suất bậc $\sqrt n \, u$, và giải thích hiện tượng đình trệ và phép làm tròn ngẫu nhiên.

## Kiến thức cần có

Từ C1 bạn cần [[floating-point-number|các số dấu phẩy động]] (@def:flp-system), [[unit-roundoff|đơn vị làm tròn]] (@def:flp-unit-roundoff), [[standard-model-floating-point|mô hình chuẩn]] (@def:flp-standard-model), sai số của phép cộng đệ quy và phép cộng theo cặp (@thm:flp-recursive-sum, @prop:flp-pairwise), [[forward-error|sai số thuận]] và [[backward-error|sai số ngược]] (@def:flp-forward-backward), và [[relative-condition-number|số điều kiện tương đối]] (@def:flp-condition-number). Bạn cũng cần sai số của phép giải hệ tam giác (@thm:dls-triangular-backward) và [[iterative-refinement|tinh chỉnh lặp]] (@def:dls-refinement). Từ A2 bạn cần $\gamma_n$ (@lem:nla-gamma), sai số của một tích trong (@prop:nla-dot), định nghĩa của một thuật toán [[backward-stability|ổn định ngược]] (@def:nla-backward-stable) và đồng nhất thức Strassen (@prop:tp-strassen). Từ Chương 1 bạn cần các vectơ đối ngẫu (@def:cond-dual-norm), chuẩn của một ma trận hạng một (@lem:cond-rank-one), định lý nhiễu (@thm:cond-perturbation) và các số điều kiện theo thành phần (@def:cond-skeel).
