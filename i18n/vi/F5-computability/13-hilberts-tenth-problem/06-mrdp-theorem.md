---
title: "Định lý MRDP"
source: content/F5-computability/13-hilberts-tenth-problem/06-mrdp-theorem.md
source_hash: "0296ed13"
translator: agent
reviewed_by: ""
---

Mọi mảnh ghép đã sẵn sàng. Chứng minh thứ nhất dưới đây đi theo các công thức của Chương 9, chứng minh thứ hai đi theo các máy của Chương 1.

## Chứng minh từ các công thức $\Sigma_1$

::: proof (Chứng minh của @thm:mrdp-mrdp)
Cho $A \subseteq \mathbb{N}^k$ là c.e. Theo @thm:ginc-ce-sigma-one, $A$ được định nghĩa bởi một công thức $\exists y_1 \cdots \exists y_n \, \varphi$ với $\varphi$ bị chặn (@def:pa-delta-zero). Vì @prop:mrdp-closure cho phép các lượng từ tồn tại, ta chỉ cần chứng minh rằng mọi công thức bị chặn định nghĩa một quan hệ Diophantus.

Đẩy mỗi phép phủ định vào trong bằng $\neg \forall z < t \, \psi \equiv \exists z < t \, \neg \psi$ cùng quy tắc đối ngẫu của nó, và bằng các luật De Morgan. Kết quả là một công thức bị chặn trong đó $\neg$ chỉ đứng trước các công thức nguyên tố. Ta chứng minh bằng quy nạp trên các công thức như vậy rằng mỗi công thức định nghĩa một quan hệ Diophantus của các biến tự do của nó. Một hạng thức của $\mathcal{L}_A$ (@def:pa-language) biểu thị một đa thức với hệ số trong $\mathbb{N}$.

Các công thức nguyên tố và phủ định của chúng. $s = t$ là Diophantus, và $s < t$ cũng vậy, dưới dạng $\exists w \, (s + w + 1 = t)$. Khi đó $s \ne t$ là $s < t \vee t < s$, và $\neg (s < t)$ là $t < s \vee s = t$.

$\wedge$, $\vee$ và $\exists z < t$. Hai trường hợp đầu là @prop:mrdp-closure, và $\exists z < t \, \psi$ là $\exists z \, (z < t \wedge \psi)$.

$\forall z < t \, \psi$. Cho $\psi$ định nghĩa quan hệ Diophantus $R(z, b)$, trong đó $b$ liệt kê các biến tự do còn lại. Khi đó $\forall z < t \, \psi$ đúng khi và chỉ khi $t = 0$, hoặc có $y$ với $y + 1 = t$ và $\forall z \le y \, R(z, b)$. Quan hệ cuối là Diophantus theo @cor:mrdp-bounded, và việc thế đa thức $t$ vào vẫn giữ tính chất đó.
:::

Cùng với @thm:mrdp-ce, các tập c.e. chính là các tập Diophantus. Định lý này là cột mốc của tập sách. Chương 1 hỏi máy tính làm được gì, và Chương 6 tìm ra bài toán dừng; giờ đây câu trả lời vươn ngược về một câu hỏi về các số nguyên mà Hilbert đặt ra năm 1900. Theo @thm:mrdp-tenth, không chương trình nào quyết định được một phương trình đa thức với hệ số nguyên có nghiệm hay không. Chứng minh mất bảy mươi năm và bốn bước (@fig:mrdp-history).

::: figure fig:mrdp-history {fig=f5-mrdp-history width=1.0}
Một trục thời gian từ bài toán của Hilbert năm 1900 tới định lý. Dạng chuẩn của Davis ra đời năm 1953 và giả thuyết của Julia Robinson năm 1952. Năm 1961 Davis, Putnam và Robinson chứng minh rằng các tập c.e. là Diophantus mũ, và năm 1970 Matiyasevich chứng minh giả thuyết đó. Các bài báo sau này đưa ra đa thức của các số nguyên tố năm 1976 và chứng minh bằng thanh ghi năm 1984.
:::

## Chứng minh từ các máy thanh ghi

Jones và Matiyasevich viết toàn bộ một lần chạy của một máy thanh ghi thành các chữ số của một vài số lớn [@jonesmatiyasevich1984]. Chứng minh của họ tránh được các công thức và định lý lượng từ bị chặn.

Một chương trình $I_1, \dots, I_n$ (@def:rgm-program) ở *dạng chuẩn* nếu nó không có $\mathrm{halt}$ và mọi đích nhảy $k$ của một $\mathrm{dec}(r, k)$ nằm trong $1, \dots, n + 1$. Mọi chương trình đều đưa được về dạng chuẩn với cùng các đầu vào làm nó dừng. Thay $\mathrm{halt}$ bằng $\mathrm{dec}(z, n + 1)$ với một thanh ghi $z$ mà chương trình không bao giờ dùng, và thay mỗi bước nhảy ra ngoài $1, \dots, n$ bằng một bước nhảy tới $n + 1$. Khi đó lần chạy dừng (@def:rgm-configuration) đúng khi nó tới dòng $n + 1$.

Cố định một lần chạy có $s$ bước và các cấu hình $(\ell_t; r_{0, t}, \dots, r_{m, t})$, và một cơ số $B = 2^K$. Đặt mỗi bước $t$ ở vị trí $B^t$: đặt $I = \sum_{t \le s} B^t$, $R_j = \sum_t r_{j, t} B^t$, cho $Z_j$ có chữ số $1$ ở những chỗ $r_{j, t} > 0$, và cho $L_i$ có chữ số $1$ ở những chỗ $\ell_t = i$. Với một dòng $i$ chứa $\mathrm{dec}(r, k)$, cho $M_i$ có chữ số $1$ ở những chỗ $\ell_t = i$ và $r_{r, t} > 0$, và đặt $X_i = L_i + Z_r - 2 M_i$.

::: proposition prop:mrdp-register (Số học hóa một lần chạy) {lean="none: chứng minh mã hóa một lần chạy của máy thanh ghi bằng các chữ số, và chứng minh này dài"}
Cho $I_1, \dots, I_n$ là một chương trình ở dạng chuẩn với các thanh ghi $R_0, \dots, R_m$, và cho $x \in \mathbb{N}^k$, với $x_j = 0$ khi $j = 0$ và khi $j > k$. Lần chạy trên $x$ tới dòng $n + 1$ khi và chỉ khi có $s$, $K$, $B$, $I$, $R_j$, $Z_j$, $L_i$, $M_i$ và $X_i$ với

1. $B = 2^K$, $B / 2 > n + 1$ và $B / 2 > x_j$ với mọi $j$;
2. $1 + (B - 1) I = B^{s + 1}$;
3. $R_j \preceq (B/2 - 1) I$;
4. $L_i, Z_j, M_i, X_i \preceq I$;
5. $L_1 + \cdots + L_{n + 1} = I$ và $L_{n + 1} = B^s$;
6. $L_i + Z_r = 2 M_i + X_i$ với mỗi dòng $i$ chứa $\mathrm{dec}(r, k)$;
7. $(B/2) Z_j \preceq R_j + (B/2 - 1) I \preceq (B/2) Z_j + (B/2 - 1) I$;
8. $L_j = [j = 1] + B S_j$, trong đó $S_j$ cộng $L_i$ cho $\mathrm{inc}$ tại $i = j - 1$, $M_i$ cho $\mathrm{dec}$ tại $i = j - 1$, và $L_i - M_i$ cho mỗi $\mathrm{dec}(r, j)$ tại $i$;
9. $R_j + B \sum M_i \equiv x_j + B R_j + B \sum L_i \pmod{B^{s + 1}}$, lấy tổng trên các dòng $i$ chứa $\mathrm{dec}$ của $R_j$ ở vế trái và $\mathrm{inc}(j)$ ở vế phải.
:::

::: proof
Nếu lần chạy tới dòng $n + 1$ sau $s$ bước, lấy các số ở trên với $B / 2 > n + 1$ và $B / 2 > x_j + s$ với mọi $j$, để mọi chữ số của $R_j$ nhỏ hơn $B/2$. Khi đó mỗi điều kiện đúng theo từng chữ số. (2) là tổng của một cấp số nhân. (6) là $[\ell] + [r > 0] = 2 [\ell \wedge r > 0] + [\text{exactly one}]$. (7) nói rằng bit $K - 1$ của chữ số $r_{j, t} + B/2 - 1$ được bật đúng khi $r_{j, t} > 0$. (8) nói bước $t + 1$ đến từ đâu, và (9) nói rằng $r_{j, t + 1} + [\text{dec}] = r_{j, t} + [\text{inc}]$ và $r_{j, 0} = x_j$.

Ta chỉ phác họa chiều ngược lại; [@jonesmatiyasevich1984] có các chi tiết. Theo (2), các số có chữ số ở các vị trí $0, \dots, s$. Theo (4) và (5), mỗi vị trí $t$ có đúng một $i$ với chữ số $1$ trong $L_i$; gọi nó là $\ell_t$. Theo (3), các chữ số của $R_j$ nhỏ hơn $B/2$, và theo (1) mỗi $x_j$ cũng vậy. Vì thế các tổng trong (7) và (9) không có phép nhớ, và (1) làm điều tương tự cho (8). Khi đó (7) làm cho $Z_j$ là chỉ báo của $r_{j, t} > 0$, và (6) làm cho $M_i$ là chỉ báo của $\ell_t = i$ và $r_{r, t} > 0$. Bằng quy nạp theo $t$, với bất biến rằng $(\ell_t; r_{0, t}, \dots)$ là cấu hình của lần chạy ở bước $t$, (8) và (9) cho bước $t + 1$. Theo (5), dòng $n + 1$ đạt được ở bước $s$.
:::

::: proof (Chứng minh thứ hai của @thm:mrdp-mrdp)
Cho $A \subseteq \mathbb{N}^k$ là c.e. Theo @def:cenum-ce, nó là miền xác định của một hàm tính được bộ phận, nên có một chương trình dừng đúng trên các đầu vào thuộc $A$ (@def:rgm-computable). Đưa chương trình đó về dạng chuẩn. Trong @prop:mrdp-register, $\preceq$ là Diophantus theo @prop:mrdp-binomial, còn $2^K$ và $B^{s + 1}$ là Diophantus theo @thm:mrdp-exponential. Các điều kiện còn lại là các phương trình đa thức và các đồng dư thức, và số ẩn chỉ phụ thuộc vào chương trình. Vậy $A$ là phép chiếu của một quan hệ Diophantus, và @prop:mrdp-closure kết thúc chứng minh.
:::

::: algorithm alg:mrdp-arithmetize (Các số của một lần chạy)
Đầu vào: một chương trình ở dạng chuẩn, một đầu vào $x$, và một giới hạn số bước.

1. Chạy chương trình. Nếu nó không tới dòng $n + 1$ trong giới hạn đó, dừng.
2. Chọn $K$ nhỏ nhất với $B/2 > n + 1$ và $B/2 > x_j + s$, và dựng mỗi số từ các chữ số của nó, bắt đầu từ bước $s$.
3. Kiểm tra các điều kiện (1) đến (9) của @prop:mrdp-register.
:::

`Arithmetize` trong gói Go thực hiện các bước này. `EvenNormal` là chương trình $\mathrm{dec}(1, 4)$, $\mathrm{dec}(1, 2)$, $\mathrm{dec}(2, 1)$, tới dòng $4$ đúng trên các đầu vào chẵn. Trên đầu vào $4$ nó chạy $s = 7$ bước, nên $K = 5$ và $B = 32$ (@fig:mrdp-register). Đổi một chữ số của $R_1$ làm hỏng điều kiện (9), và `Check` báo lỗi đó.

::: figure fig:mrdp-register {fig=f5-mrdp-register width=1.0}
Lần chạy của `EvenNormal` trên đầu vào $4$, mỗi cột cho một bước $t = 0, \dots, 7$, trong cơ số $B = 32$. Hàng $R_1$ có các chữ số $4, 3, 2, 2, 1, 0, 0, 0$, nên $R_1 = 1116260$. Các hàng $L_1, L_2, L_3, L_4$ đánh dấu dòng của mỗi bước, còn $Z_1$, $M_1$, $X_1$ tuân theo các điều kiện (6) và (7).
:::

::: check chk:mrdp-theorem
1. Trong chứng minh thứ nhất, bước nào dùng định lý lượng từ bị chặn?
2. Trong @fig:mrdp-register, hãy đọc ra các chữ số của $L_1$ và $M_1$.
3. Vì sao dạng chuẩn dùng một thanh ghi mà chương trình không bao giờ dùng?
:::
