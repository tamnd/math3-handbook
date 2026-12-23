---
title: "Liên kết: độ lớn của một tập"
source: content/T5-local-fields/02-completions/10-lcmp-link-n6.md
source_hash: "7c30d3df"
translator: agent
reviewed_by: ""
---

Mục này nhìn về phía trước, tới N6 Độ đo và tích phân. Không mục nào sau đó của cuốn sách phụ thuộc vào nó.

## Giá trị tuyệt đối như một hệ số của độ đo {#sec:lcmp-n6-link link=N6}

Cho $K$ là một trường địa phương với $q$ phần tử trong trường thặng dư. Nhóm cộng của nó là compact địa phương. Theo một định lý của N6, nó có một [[haar-measure|độ đo Haar]] $\mu$, tức là một độ đo với $\mu(x + E) = \mu(E)$ với mọi $x \in K$ và mọi tập Borel $E$. Độ đo này hữu hạn trên các tập compact và dương trên các tập mở khác rỗng. Với các tính chất đó, $\mu$ là duy nhất, sai khác một thừa số hằng (@thm:rmk-haar). Ta chọn thừa số này sao cho $\mu(\mathcal{O}_K) = 1$.

Vành $\mathcal{O}_K$ là hợp rời của $q^n$ tập tịnh tiến của $\pi^n\mathcal{O}_K$ (@exr:lcmp-index). Các tập này có cùng độ đo, nên $\mu(\pi^n\mathcal{O}_K) = q^{-n}$. Một đĩa của $\mathbb{Q}_p$ với bán kính $p^{-n}$ có độ đo $p^{-n}$. Tập các phần tử khả nghịch có độ đo $\mu(U_K) = \mu(\mathcal{O}_K) - \mu(\pi\mathcal{O}_K) = 1 - \frac1q$.

::: proposition prop:lcmp-haar (Giá trị tuyệt đối chuẩn hóa như một hệ số) {lean="none: Mathlib có đặc trưng Haar của một trường, nhưng không có đẳng thức của nó với giá trị tuyệt đối chuẩn hóa"}
Với $x \in K^\times$ và mỗi tập Borel $E \subseteq K$, ta có $\mu(xE) = \lvert x \rvert_K \, \mu(E)$.
:::

::: proof
Phép nhân với $x$ là một phép đồng phôi của $K$ và một tự đẳng cấu của nhóm cộng của nó. Vậy $E \mapsto \mu(xE)$ cũng là một độ đo Haar, và nó bằng $c\mu$ với một số $c > 0$. Lấy $E = \mathcal{O}_K$ và $x = \pi^nu$ với $u$ khả nghịch. Khi đó $xE = \pi^n\mathcal{O}_K$, và $c = \mu(\pi^n\mathcal{O}_K) = q^{-n} = \lvert x \rvert_K$; với $n < 0$, điều này đúng vì $\mathcal{O}_K = \pi^{-n}(\pi^n\mathcal{O}_K)$.
:::

Công thức này cũng có nghĩa đối với các trường địa phương Archimedes. Trên $\mathbb{R}$, hệ số là $\lvert x \rvert$ thông thường. Trên $\mathbb{C}$, hệ số là $\lvert x \rvert^2$, vì phép nhân với $x$ nhân diện tích với $\lvert x \rvert^2$. Đây chính là bình phương mà công thức tích của một trường số cần có tại một chỗ phức (@thm:padl-places). Vậy chỉ một định nghĩa đã cho ta hệ số đúng tại mọi chỗ: $x$ làm độ đo lớn lên bao nhiêu lần?
