---
title: Các ma trận đối xứng
source: content/C3-numerical-linear-algebra/03-lu-cholesky/05-luc-symmetric.md
source_hash: "56061020"
translator: agent
reviewed_by: ""
---

Một ma trận đối xứng có số phần tử độc lập bằng một nửa so với một ma trận tổng quát, và phép phân tích của nó nên tốn một nửa chi phí. Với một ma trận xác định dương, đó là phân tích Cholesky $A = L L^{\mathsf T}$ của A1 (@thm:cholesky, @alg:cholesky). Nó tốn khoảng $\frac{1}{3} n^{3}$ flop, không cần chọn trụ, và C1 đã chứng minh nó ổn định ngược mà không cần hệ số tăng trưởng (@thm:dls-cholesky-stable). @thm:luc-schur-spd là lý do: mọi phần bù Schur đều xác định dương, nên mọi phần tử trụ đều dương. Với một ma trận đối xứng không xác định, không điều nào trong số này đúng.

## Phân tích LDLᵀ

Các phép đổi chỗ hàng không kèm các phép đổi chỗ cột tương ứng phá hủy tính đối xứng. Một phép đổi chỗ đối xứng, đổi các hàng $i$ và $j$ cùng với các cột $i$ và $j$, giữ được nó: $P A P^{\mathsf T}$ đối xứng với mọi ma trận hoán vị $P$.

::: definition def:luc-ldlt (Phân tích LDLᵀ)
Một **phân tích LDLᵀ** của một ma trận đối xứng $A$ là $P A P^{\mathsf T} = L D L^{\mathsf T}$, trong đó $P$ là một ma trận hoán vị, $L$ là tam giác dưới đơn vị, và $D$ đối xứng và chéo khối với các khối cấp 1 hoặc 2. Khi $D$ có một khối cấp 2 ở các hàng $k$ và $k + 1$, phần tử $l_{k + 1, k}$ của $L$ bằng 0.
:::

::: lean def:luc-ldlt
:::

Khi mọi khối đều có cấp 1 và $P = I$, đây là phép phân tích $A = L D L^{\mathsf T}$ của A1 (@eq:ldlt) với một $D$ đường chéo.

::: proposition prop:luc-ldlt-exists (LDLᵀ không chọn trụ) {lean="none: Mathlib chỉ có phân tích LDL cho ma trận xác định dương, còn trường hợp các khối đầu khả nghịch cần phép khử không chọn trụ"}
Cho $A$ đối xứng cấp $n$, và cho các khối đầu $A_k$ cấp $k$ của nó khả nghịch với $k = 1, \dots, n - 1$. Khi đó $A = L D L^{\mathsf T}$ với $L$ tam giác dưới đơn vị và $D$ đường chéo, và $d_k = \det A_k / \det A_{k - 1}$, với $\det A_0 = 1$.
:::

::: proof
Theo phần 1 của @prop:luc-schur-det, $\det A_k$ là tích của $k$ phần tử trụ đầu tiên của phép khử. Vậy các phần tử trụ $d_1, \dots, d_{n - 1}$ khác không, phép khử chạy tới cuối mà không đổi chỗ, và @thm:lu cho $A = L U$ với $u_{kk} = d_k = \det A_k / \det A_{k - 1}$. Viết $U = D M^{\mathsf T}$, trong đó $D$ là đường chéo của $U$ và $M$ là tam giác dưới đơn vị. Khi đó
$$ L^{-1} A L^{-\mathsf T} = D M^{\mathsf T} L^{-\mathsf T} . $$
Vế trái đối xứng. Vế phải là tam giác trên, vì $M^{\mathsf T} L^{-\mathsf T}$ là tam giác trên đơn vị. Vậy cả hai vế đều là đường chéo, và vế phải bằng $D$. Do đó hàng $k$ của $M^{\mathsf T} L^{-\mathsf T}$ là $e_k^{\mathsf T}$ khi $d_k \ne 0$, điều này đúng với $k < n$, và hàng $n$ là $e_n^{\mathsf T}$ vì ma trận là tam giác trên đơn vị. Do đó $M^{\mathsf T} L^{-\mathsf T} = I$, nên $M = L$ và $A = L D L^{\mathsf T}$.
:::

Phép phân tích tốn khoảng $\frac{1}{3} n^{3}$ flop, vì phép cập nhật mỗi phần bù Schur chỉ cần tam giác dưới của nó. Nhưng giả thiết của @prop:luc-ldlt-exists có thể không thỏa, và các phép đổi chỗ đối xứng không phải lúc nào cũng sửa được. Ma trận
$$ J = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} $$
khả nghịch và đối xứng. Cả hai hoán vị đều cho $P J P^{\mathsf T} = J$, và $J = L D L^{\mathsf T}$ với một $D$ đường chéo sẽ cần $d_1 = j_{11} = 0$ và rồi $l_{21} d_1 = j_{21} = 1$. Vậy chính $J$ phải là phần tử trụ, một khối cấp 2 trong $D$. Khi mọi phần tử đường chéo đều nhỏ so với các phần tử ngoài đường chéo, các phần tử trụ cấp 1 nhỏ và sự tăng trưởng lớn.

## Chọn trụ của Bunch và Kaufman

J. R. Bunch và L. Kaufman tìm ra một chiến lược tìm trong nhiều nhất hai cột ở mỗi bước, rẻ gần bằng chọn trụ một phần, và chặn được sự tăng trưởng [@bunch1977]. Nó dùng số
$$ \alpha = \frac{1 + \sqrt{17}}{8} \approx 0.6404 . $$ {#eq:luc-alpha}

::: definition def:luc-bunch-kaufman (Chọn trụ Bunch-Kaufman)
Ở bước $k$ của phân tích LDLᵀ của một ma trận đối xứng, gọi $\lambda$ là giá trị tuyệt đối lớn nhất của các phần tử dưới đường chéo trong cột $k$ của khối đang xử lý. Gọi $r$ là hàng của một phần tử như vậy. Nếu $\lambda = 0$, cột này đã được khử, và $a_{kk}$ là một phần tử trụ cấp 1. Ngược lại, gọi $\sigma$ là giá trị tuyệt đối lớn nhất của các phần tử ngoài đường chéo trong cột $r$. **Chọn trụ Bunch-Kaufman** lấy:

1. phần tử trụ $a_{kk}$ cấp 1 nếu $\lvert a_{kk} \rvert \ge \alpha \lambda$;
2. nếu không, phần tử trụ $a_{kk}$ cấp 1 nếu $\lvert a_{kk} \rvert \sigma \ge \alpha \lambda^{2}$;
3. nếu không, phần tử trụ $a_{rr}$ cấp 1, sau phép đổi chỗ đối xứng của $k$ và $r$, nếu $\lvert a_{rr} \rvert \ge \alpha \sigma$;
4. nếu không, phần tử trụ $\begin{pmatrix} a_{kk} & a_{rk} \\ a_{rk} & a_{rr} \end{pmatrix}$ cấp 2, sau phép đổi chỗ đối xứng của $k + 1$ và $r$.
:::

::: lean def:luc-bunch-kaufman
:::

Hàm `BunchKaufman` thực hiện lựa chọn này rồi khử một hoặc hai cột.

Một phần tử trụ cấp 1 với các phần tử $a_{ik}$ bên dưới nó thay khối đang xử lý bằng phần bù Schur của nó, $a_{ij} \leftarrow a_{ij} - a_{ik} a_{kj} / a_{kk}$. Một phần tử trụ $E$ cấp 2 với khối $C$ gồm hai cột bên dưới nó thay khối đang xử lý bằng $A_{22} - C E^{-1} C^{\mathsf T}$, lại là một phần bù Schur. Hệ số tăng trưởng $\rho_n$ là tỉ số giữa phần tử lớn nhất của mọi khối này và phần tử lớn nhất của $A$, như trong C1.

::: theorem thm:luc-bunch-kaufman-growth (Sự tăng trưởng của chọn trụ Bunch-Kaufman) {lean="none: cận nói về toàn bộ quá trình chạy của thuật toán chọn trụ, và Mathlib không có phép khử đối xứng với chọn trụ"}
Cho $A$ đối xứng và khả nghịch. Khi đó mọi phần tử trụ mà chọn trụ Bunch-Kaufman chọn đều khả nghịch, và
$$ \rho_n \le \Bigl( 1 + \frac{1}{\alpha} \Bigr)^{n - 1} \approx 2.56^{\, n - 1} . $$ {#eq:luc-bk-growth}
:::

::: proof
Gọi $\mu$ là giá trị tuyệt đối lớn nhất trong khối đang xử lý trước một bước. Vì cột $r$ chứa phần tử $a_{kr}$ có độ lớn $\lambda$, ta có $\lambda \le \sigma \le \mu$. Ta chứng minh rằng một bước với một phần tử trụ cấp 1 nhân $\mu$ với nhiều nhất $1 + 1/\alpha$, và một bước với một phần tử trụ cấp 2 nhân với nhiều nhất $1 + 2/(1 - \alpha)$.

Trường hợp 1: $\lvert a_{ik} / a_{kk} \rvert \le \lambda / (\alpha \lambda) = 1/\alpha$, nên $\lvert a_{ij} - (a_{ik} / a_{kk}) a_{kj} \rvert \le \mu + \mu/\alpha$. Trường hợp 2: $\lvert a_{ik} a_{kj} / a_{kk} \rvert \le \lambda^{2} / \lvert a_{kk} \rvert \le \sigma/\alpha \le \mu/\alpha$. Trường hợp 3: các phần tử ngoài đường chéo của cột $r$ không quá $\sigma$ và phần tử trụ ít nhất là $\alpha \sigma$, nên các hệ số nhân có độ lớn không quá $1/\alpha$, như trong trường hợp 1. Trong các trường hợp 1 và 3, phần tử trụ khác không vì $\lambda > 0$. Trong trường hợp 2, nó khác không theo bất đẳng thức của trường hợp này. Nếu $\lambda = 0$, cột $k$ của khối đang xử lý bằng 0 ngoài đường chéo, và khối đang xử lý khả nghịch theo phần 2 của @prop:luc-schur-det, nên $a_{kk} \ne 0$; bước này không thay đổi gì khác.

Trường hợp 4: ở đây $\lvert a_{kk} \rvert < \alpha \lambda^{2}/\sigma$ và $\lvert a_{rr} \rvert < \alpha \sigma$, nên $\lvert a_{kk} a_{rr} \rvert < \alpha^{2} \lambda^{2}$ và
$$ \lvert \det E \rvert = \lvert a_{kk} a_{rr} - a_{rk}^{2} \rvert \ge \lambda^{2} - \lvert a_{kk} a_{rr} \rvert > (1 - \alpha^{2}) \lambda^{2} > 0 . $$
Do đó nghịch đảo $E^{-1} = \frac{1}{\det E} \begin{pmatrix} a_{rr} & -a_{rk} \\ -a_{rk} & a_{kk} \end{pmatrix}$ có các phần tử với giá trị tuyệt đối không quá các phần tử của $\frac{1}{(1 - \alpha^{2}) \lambda^{2}} \begin{pmatrix} \alpha \sigma & \lambda \\ \lambda & \alpha \lambda^{2}/\sigma \end{pmatrix}$. Một hàng của $C$ có một phần tử có độ lớn không quá $\lambda$ từ cột $k$ và một phần tử có độ lớn không quá $\sigma$ từ cột $r$. Vậy mỗi phần tử của $C E^{-1} C^{\mathsf T}$ không quá
$$ \frac{\lambda^{2} \alpha \sigma + 2 \lambda \sigma \lambda + \sigma^{2} \alpha \lambda^{2}/\sigma}{(1 - \alpha^{2}) \lambda^{2}} = \frac{2 (1 + \alpha) \sigma}{1 - \alpha^{2}} = \frac{2 \sigma}{1 - \alpha} \le \frac{2 \mu}{1 - \alpha} . $$

Số $\alpha$ của @eq:luc-alpha là nghiệm của $4 \alpha^{2} - \alpha - 1 = 0$, và phương trình này tương đương với $(1 + 1/\alpha)^{2} = 1 + 2/(1 - \alpha)$ (@exr:luc-alpha). Vậy một bước cấp 2, bước khử hai cột, làm $\mu$ tăng nhiều nhất $(1 + 1/\alpha)^{2}$ lần, bằng hai bước cấp 1. Mọi bước làm thay đổi khối đang xử lý đều để lại ít nhất một cột sau nó, nên nhiều nhất $n - 1$ cột được khử kèm một phép cập nhật, và @eq:luc-bk-growth được suy ra.
:::

Cận này lớn hơn cận $2^{n - 1}$ của chọn trụ một phần, và, giống như ở đó, các ma trận của thực tế ở xa nó. Phép kiểm thử `TestBunchKaufman` phân tích các ma trận đối xứng ngẫu nhiên $B + B^{\mathsf T}$, với $B$ chuẩn tắc tiêu chuẩn. Với $n = 5$, 20 và 100, nó thấy 1, 4 và 25 phần tử trụ cấp 2, các hệ số tăng trưởng 2.18, 2.78 và 11.4, và $\max \lvert P A P^{\mathsf T} - L D L^{\mathsf T} \rvert / \max \lvert a_{ij} \rvert$ bằng $4.6 \cdot 10^{-16}$, $1.1 \cdot 10^{-15}$ và $3.5 \cdot 10^{-14}$. N. Higham đã chứng minh rằng phép phân tích với cách chọn trụ này ổn định ngược theo chuẩn [@higham2002, Chapter 11].

Vẫn còn một điểm yếu. Cận này nói về các phần tử của các phần bù Schur, không phải các phần tử của $L$. Trong trường hợp 2, các hệ số nhân $a_{ik}/a_{kk}$ có thể lớn tới $\sigma/(\alpha \lambda)$, một đại lượng không bị chặn. C. Ashcraft, R. Grimes và J. Lewis đã chỉ ra rằng các phần tử lớn của $L$ có thể làm hỏng nghiệm. Họ đề xuất một phép tìm kiểu quân xe cho phần tử trụ cấp 2, phép tìm này chặn các phần tử của $L$ bởi $\max(1/\alpha, 1/(1 - \alpha))$ [@ashcraft1998]. LAPACK cung cấp cả hai dạng.

::: check chk:luc-symmetric
1. Trường hợp nào của @def:luc-bunch-kaufman áp dụng cho $J$, và $L$ và $D$ là gì?
2. Tính $\alpha$ của @eq:luc-alpha tới bốn chữ số và $1 + 1/\alpha$ tới ba chữ số.
3. Vì sao một phép đổi chỗ đối xứng giữ một ma trận đối xứng?
:::
