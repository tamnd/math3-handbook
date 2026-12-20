---
title: Đếm và cái giá
source: content/F2-logic/01-propositional-formulas/07-plf-counting.md
source_hash: "e4babffb"
translator: agent
reviewed_by: ""
---

Một bảng chân trị của $n$ biến có $2^n$ dòng. Mục này đếm các hàm chân trị, các công thức có một hình dạng cố định, và cái giá của phương pháp của F1. Phép đếm cuối cùng dẫn tới hai chương tiếp theo.

## Hàm chân trị

Một *hàm chân trị* của $n$ biến là một hàm từ $\{0, 1\}^n$ vào $\{0, 1\}$. Mỗi công thức $\varphi$ với $\operatorname{var}(\varphi) \subseteq \{p_1, \dots, p_n\}$ xác định một hàm như vậy: nó gửi $(a_1, \dots, a_n)$ tới $\overline{v}(\varphi)$, trong đó $v(p_i) = a_i$. Theo @prop:plf-coincidence, giá trị của $v$ trên các biến khác không quan trọng. Hàm chân trị của $\varphi$ là bảng chân trị của nó được đọc như một hàm, và hai công thức tương đương đúng khi chúng xác định cùng một hàm chân trị.

::: proposition prop:plf-truth-function-count (Số các hàm chân trị)
Có $2^{2^n}$ hàm chân trị của $n$ biến. Vậy các công thức theo $p_1, \dots, p_n$ chia thành nhiều nhất $2^{2^n}$ lớp công thức tương đương.
:::

::: proof
Tập $\{0, 1\}^n$ có $2^n$ phần tử. Một hàm từ tập đó vào $\{0, 1\}$ chọn một trong 2 giá trị tại mỗi phần tử trong $2^n$ phần tử này, một cách độc lập, nên có $2^{2^n}$ hàm như vậy. Các công thức tương đương xác định cùng một hàm, và các công thức xác định cùng một hàm thì tương đương; vậy các lớp ứng với một số trong các hàm.
:::

::: lean prop:plf-truth-function-count
:::

Với $n = 1$, có 4 hàm chân trị: các hằng 0 và 1, hàm đồng nhất, và phép phủ định. Chúng thuộc về $\bot$, $\neg \bot$, $p$ và $\neg p$. Với $n = 2$, có 16 hàm, trong đó có các hàm của $\wedge$, $\vee$, $\to$ và $\leftrightarrow$, và hàm “không phải cả hai”, mà F1 đã gặp dưới tên NAND. Chương 2 chứng minh rằng mọi hàm chân trị là hàm của một công thức nào đó, nên số lớp đúng bằng $2^{2^n}$.

@fig:plf-truth-function-growth so sánh hai số đếm trên một thang logarit. Số dòng tăng như $2^n$, là một đường thẳng trên thang đó. Số hàm chân trị tăng như $2^{2^n}$, mà bản thân nó tăng theo hàm mũ trên thang đó: với $n = 5$, có hơn bốn tỷ hàm chân trị, mỗi hàm có một bảng chỉ gồm 32 dòng.

::: figure fig:plf-truth-function-growth {fig=f2-plf-truth-function-growth width=0.5}
Số dòng $2^n$ của một bảng chân trị, và số hàm chân trị $2^{2^n}$, với $n = 1, \dots, 5$, trên một thang logarit.
:::

## Đếm công thức

Có vô hạn công thức, ngay cả với một biến: $p$, $\neg p$, $\neg \neg p$, và cứ thế. Gọi $T_n$ là số công thức chỉ được dựng từ biến $p$ và phép nối $\wedge$, với đúng $n$ lần xuất hiện của $\wedge$. Khi đó $T_0 = 1$, ứng với công thức $p$, và $T_1 = 1$, ứng với $(p \wedge p)$. Với $n = 2$ có $((p \wedge p) \wedge p)$ và $(p \wedge (p \wedge p))$, nên $T_2 = 2$.

::: proposition prop:plf-catalan (Một công thức truy hồi cho số đếm)
$T_0 = 1$, và với $n \geq 1$,
$$ T_n = \sum_{k=0}^{n-1} T_k \, T_{n-1-k} . $$ {#eq:plf-catalan}
:::

::: proof
Một công thức có hình dạng này với $n \geq 1$ phép nối là $(\psi \wedge \chi)$, trong đó $\psi$ và $\chi$ có cùng hình dạng. Nếu $\psi$ có $k$ phép nối thì $\chi$ có $n - 1 - k$ phép nối, và $k$ chạy từ 0 tới $n - 1$. Với mỗi $k$, có $T_k$ cách chọn $\psi$ và $T_{n-1-k}$ cách chọn $\chi$. Theo @thm:plf-unique-readability, các cách chọn khác nhau cho các công thức khác nhau: công thức xác định $\psi$ và $\chi$. Vậy số đếm là tổng đó.
:::

::: lean prop:plf-catalan
:::

Công thức truy hồi cho $1, 1, 2, 5, 14, 42, 132$ với $n = 0, \dots, 6$. Đây là các số Catalan, và dạng đóng là $T_n = \frac{1}{n+1} \binom{2n}{n}$ (@exr:plf-catalan). Chứng minh đã dùng tính đọc duy nhất ở bước “các cách chọn khác nhau cho các công thức khác nhau”. Nếu không có nó, tổng sẽ đếm các cách đọc, chứ không phải các xâu. Các số Catalan đếm số cách đặt dấu ngoặc vào $p \wedge p \wedge \dots \wedge p$, và đây là cùng một số đếm, được đọc theo chiều ngược lại.

Lấy cả bốn phép nối hai ngôi và $m$ biến. Mỗi nút phép nối trong $n$ nút có 4 nhãn và mỗi lá trong $n + 1$ lá có $m$ nhãn. Vậy có $T_n \, 4^n \, m^{n+1}$ công thức với $n$ phép nối hai ngôi và không có $\neg$ hay $\bot$. Phép thử Go của gói examples/F2/formula đếm các công thức theo $p$ và $q$ được dựng bằng $\neg$ và $\wedge$. Nó kiểm tra số đếm với mỗi số phép nối so với một công thức truy hồi loại này (@exr:plf-count-neg-and).

## Cái giá của bảng chân trị

Bảng chân trị quyết định mỗi câu hỏi của chương này. $\varphi$ có phải là một hằng đúng không? $\Gamma$ có thỏa được không, với $\Gamma$ hữu hạn? Có $\Gamma \models \varphi$ không? Theo @prop:plf-coincidence và @prop:plf-consequence-unsat, mỗi câu hỏi trở thành việc kiểm tra mọi phép gán trong $2^n$ phép gán cho $n$ biến có liên quan. Với cái giá cỡ $2^n \ell$ cho một công thức có độ dài $\ell$, điều này ổn với $n = 10$ và vô dụng với $n = 100$: $2^{100}$ lớn hơn $10^{30}$, và không máy tính nào liệt kê được nhiều dòng như vậy.

Các công thức với hàng trăm biến là chuyện thường gặp. Một mạch cộng hai số 64 bit có 128 đầu vào, và khẳng định rằng nó cộng đúng là một hằng đúng theo các biến đó. Có hai hướng đi tiếp, và hai chương tiếp theo đi theo hai hướng đó.

- Tìm kiếm cẩn thận hơn. Phần lớn các dòng của một bảng giống nhau, và một phương pháp tốt loại bỏ nhiều dòng cùng lúc. Chương 2 phát triển các dạng chuẩn và thuật toán DPLL, thuật toán quyết định tính thỏa được nhanh trên nhiều công thức nảy sinh trong thực tế, dù trong trường hợp xấu nhất nó vẫn tốn thời gian mũ.
- Chứng minh thay vì kiểm tra. Một chứng minh rằng $\varphi$ là một hằng đúng có thể ngắn hơn nhiều so với bảng của nó. Chương 3 định nghĩa chứng minh như những đối tượng hình thức, và Chương 4 chỉ ra rằng mọi hằng đúng đều có một chứng minh.

Theo những gì ta biết, không hướng nào loại bỏ được cái giá mũ trong mọi trường hợp. Liệu một chương trình có quyết định được tính thỏa được trong thời gian đa thức theo độ dài của công thức hay không là câu hỏi P và NP, một câu hỏi còn mở. Chương 2 phát biểu bài toán cẩn thận hơn.

::: check chk:plf-counting
1. Có bao nhiêu hàm chân trị của 3 biến? Có bao nhiêu hàm trong số đó nhận giá trị 1 ở đúng một dòng?
2. Hãy dùng @eq:plf-catalan để tính $T_4$, và liệt kê năm công thức được đếm bởi $T_3$.
3. Một công thức có 20 biến, và mỗi lần tính giá trị của nó mất một micro giây. Bảng chân trị của nó mất bao lâu?
:::
