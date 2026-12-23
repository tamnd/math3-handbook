---
title: Chương trình phổ dụng
source: content/F5-computability/06-halting-problem/02-halt-universal.md
source_hash: "17eede60"
translator: agent
reviewed_by: ""
---

Một máy tính chạy các chương trình mà nó đọc từ bộ nhớ của nó, như dữ liệu. Turing đã thấy điều này năm 1936 [@turing1937]: một máy có thể làm công việc của mọi máy, nếu nó được cho bảng của máy đó. Mục này dựng một chương trình như vậy cho máy thanh ghi, trước hết từ dạng chuẩn của Chương 4 và sau đó như một trình thông dịch.

::: definition def:halt-universal (Hàm phổ dụng, chương trình phổ dụng)
Với $k \ge 1$, **hàm phổ dụng** $k$ đối số là hàm bộ phận
$$ \Phi_k(e, x_1, \dots, x_k) \simeq \varphi^{(k)}_e(x_1, \dots, x_k). $$
Một chương trình tính $\Phi_k$ là một *chương trình phổ dụng*. Ta viết $\Phi$ thay cho $\Phi_1$.
:::

::: lean def:halt-universal
:::

::: theorem thm:halt-universal (Hàm phổ dụng tính được)
Với mỗi $k \ge 1$, hàm phổ dụng $\Phi_k$ tính được. Vậy có một chương trình $U_k$ mà, khi được cho $e$ và $x \in \mathbb{N}^k$, dừng đúng khi $P_e$ dừng trên $x$, và khi đó cho cùng đầu ra.
:::

::: proof
Theo @thm:murec-normal-form, $\Phi_k(e, x) \simeq U(\mu s \, [\, T_k(e, x, s) \,])$, với $T_k$ và $U$ đệ quy nguyên thủy; hàm đầu ra $U$ này không phải là chương trình $U_k$. Vế phải được dựng bằng phép hợp và một phép cực tiểu hóa từ các hàm đệ quy nguyên thủy của $(e, x)$, nên nó là một hàm đệ quy bộ phận $k + 1$ đối số (@def:murec-partial-recursive). Theo @thm:murec-recursive-computable, nó tính được.
:::

::: lean thm:halt-universal
:::

Một chương trình phổ dụng cũng có thể thực hiện lần lượt từng lệnh, như một máy tính.

## Một trình thông dịch

Các thanh ghi $R_0, R_1, \dots$ của $P_e$ chứa hữu hạn số khác $0$, nên trình thông dịch giữ tất cả chúng trong một số,
$$ G = 2^{R_0} \, 3^{R_1} \, 5^{R_2} \cdots = \prod_{r \ge 0} p_{r + 1}^{R_r}, $$ {#eq:halt-registers}
với các số nguyên tố được đếm từ $p_1 = 2$ như trong @exr:rgm-nth-prime, lùi một vị trí so với Chương 3. Theo tính phân tích duy nhất, $G$ xác định các thanh ghi. Lệnh $\mathrm{inc}(r)$ nhân $G$ với $p_{r + 1}$, và $R_r > 0$ đúng khi $p_{r + 1}$ chia hết $G$, khi đó $\mathrm{dec}(r, j)$ chia $G$ cho $p_{r + 1}$.

::: algorithm alg:halt-universal (Chương trình phổ dụng)
1. đầu vào: $e$ và $x_1, \dots, x_k$; $G \leftarrow p_2^{x_1} \cdots p_{k + 1}^{x_k}$; $\ell \leftarrow 1$
2. lấy lệnh: $c \leftarrow \operatorname{entry}(e, \ell)$; nếu $c = 0$ thì trả về số mũ của $2$ trong $G$
3. nếu $c$ lẻ: $r \leftarrow (c - 1)/2$; $G \leftarrow G \cdot p_{r + 1}$; $\ell \leftarrow \ell + 1$; đi tới 2
4. ngược lại $(r, j) \leftarrow (\pi_1(\tfrac{c - 2}{2}), \pi_2(\tfrac{c - 2}{2}))$; nếu $p_{r + 1}$ chia hết $G$ thì $G \leftarrow G / p_{r + 1}$ và $\ell \leftarrow \ell + 1$, ngược lại $\ell \leftarrow j$; đi tới 2
:::

Bước 2 dùng sự kiện $\operatorname{entry}(e, \ell) = 0$ khi $\ell = 0$ hoặc $\ell$ lớn hơn độ dài của $e$ (@thm:rgm-sequence-coding). Vậy một phép thử bao quát cả ba cách một lần chạy dừng: tại $\mathrm{halt}$, có số là $0$, và tại một số thứ tự lệnh nhỏ hơn $1$ hoặc vượt quá cuối. @fig:halt-universal vẽ vòng lặp này. Mỗi vòng của nó thực hiện một bước của $P_e$, nên trình thông dịch chạy một vòng cho mỗi bước của lần chạy, và thêm một vòng trong đó nó lấy ra $0$.

::: figure fig:halt-universal {fig=f5-halt-universal width=1.0}
Chương trình phổ dụng như một vòng lặp. Nó lấy số $c$ của lệnh $\ell$ từ $e$, giải mã số đó, và thay đổi $G$ và $\ell$ như lệnh sẽ thay đổi các thanh ghi và số thứ tự lệnh. Việc lấy ra $0$ kết thúc vòng lặp, và đầu ra $R_0$ được đọc ra như số mũ của $2$ trong $G$.
:::

::: proof (của @thm:halt-universal, bằng trình thông dịch)
Mỗi dòng của @alg:halt-universal là một macro của Chương 1. Các chương trình của @sec:rgm-coding và @sec:rgm-computable tính $\operatorname{entry}$, $\pi_1$, $\pi_2$, tích và thương, và @exr:rgm-nth-prime tính số nguyên tố thứ $n$. Mỗi phép thử là một lời gọi Rem theo sau bởi một lệnh $\mathrm{dec}$. Theo @prop:rgm-macro, chương trình macro khai triển thành một chương trình thanh ghi thông thường. Quy nạp theo $t$, sau vòng $t$, cặp $(\ell, G)$ là số thứ tự lệnh và mã @eq:halt-registers của cấu hình $c_t$ của lần chạy của $P_e$ trên $x$. Vậy vòng lặp kết thúc đúng khi lần chạy dừng, với $R_0 = \varphi^{(k)}_e(x)$ là số mũ của $2$.
:::

Hàm Go `UniversalTrace` thực hiện @alg:halt-universal trên các số nguyên lớn, và @fig:halt-universal-trace chạy nó trên Add với đầu vào $1, 1$. Các phép kiểm thử của gói so sánh nó với các lần chạy trực tiếp của $P_e$ với mọi $e < 3000$ và $x \le 3$. Hàm `UniversalMacro` viết trình thông dịch thành một chương trình macro, mà bản khai triển $U_1$ có $1234$ lệnh và $137$ thanh ghi. Nó chậm: trên $P_{24}$, chương trình tính dấu của $x$ trong nhiều nhất $2$ bước, $U_1$ mất $6460$ bước với $x = 3$.

::: figure fig:halt-universal-trace {fig=f5-halt-universal-trace width=1.0}
Trình thông dịch chạy Add trên $1, 1$. Mỗi hàng là một vòng: số thứ tự lệnh $\ell$, số $c$ lấy từ $e$, lệnh mà nó mã hóa, và $G$ trước lệnh đó, cùng các thanh ghi $R_0, R_1, R_2$ mà $G$ mã hóa. Lần chạy của Add mất $8$ bước; vòng thứ chín lấy ra $c = 0$ và trả về $2$, số mũ của $2$ trong $G = 4$.
:::

## Một máy Turing phổ dụng

Một **máy Turing phổ dụng** là một máy Turing tính hàm phổ dụng: trên đầu vào $1^e \sqcup 1^x$, nó dừng đúng khi $\varphi_e(x) \downarrow$, và khi đó cho đầu ra $\varphi_e(x)$. Theo @thm:turm-equivalence, $U_1$ cho ta một máy như vậy. Turing đã dựng trực tiếp máy phổ dụng của ông, với bảng cần chạy được viết trên băng của nó [@turing1937].

Mathlib phát biểu @thm:halt-universal dưới dạng `Nat.Partrec.Code.eval_part : Partrec₂ Nat.Partrec.Code.eval`: phép đánh giá các mã, một hàm của mã và đầu vào, tự nó là đệ quy bộ phận.

::: check chk:halt-universal
1. $G$ bằng bao nhiêu với các thanh ghi $R_0 = 2$, $R_1 = 0$, $R_2 = 1$? $G = 90$ mã hóa những thanh ghi nào?
2. Trình thông dịch lấy ra $c = 24$. Đó là lệnh nào, và trình thông dịch làm gì khi $G = 10$?
3. Trình thông dịch chạy bao nhiêu vòng trên một chương trình chạy $t$ bước rồi dừng?
:::
