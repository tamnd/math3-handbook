---
title: "Tóm tắt"
source: content/N24-integral-equations/07-singular-equations/summary.md
source_hash: "1fe43e9d"
translator: agent
reviewed_by: ""
---

- Tấm phẳng trong một dòng khí dẫn đến một phương trình có giá trị chính trên một khoảng. Phương trình này có vô hạn nghiệm. Điều kiện mật độ hữu hạn ở mép sau chọn ra một nghiệm, và nghiệm này cho hệ số lực nâng $2\pi\alpha$ (@ex:siec-plate, @eq:siec-lift).
- Trên một đường cong kín, phương trình $a\varphi + bS\varphi = f$ với các hằng số $a^2 \ne b^2$ có nghiệm duy nhất $\frac{af - bSf}{a^2 - b^2}$, vì $S^2 = I$. Với $a^2 = b^2$, cả sự tồn tại lẫn tính duy nhất đều sai, và sai theo vô hạn chiều (@thm:siec-constant).
- Hoán tử $[a, S] = aS - Sa$ là compact trên $L^2(\Gamma)$ với mỗi hàm liên tục $a$ (@lem:siec-commutator). Vậy với các hệ số liên tục có $a^2 \ne b^2$ ở mọi nơi, và với một nhân kỳ dị yếu $k$, toán tử $A = aI + bS + K$ có toán tử chính quy hóa $\frac{1}{a^2 - b^2}(aI - bS)$. Toán tử $A$ là một toán tử Fredholm (@thm:siec-fredholm).
- Phương trình $A\varphi = f$ có nghiệm khi và chỉ khi $\int_\Gamma f\psi \, dt = 0$ với mỗi nghiệm $\psi$ của phương trình chuyển vị thuần nhất. Hai hạt nhân có số chiều hữu hạn, và hai số chiều này có thể khác nhau (@thm:siec-solvability, @ex:siec-solvability). Với dữ kiện Hölder, các nghiệm trong $L^2(\Gamma)$ là liên tục Hölder (@prop:siec-regularity).
- Trên khoảng, $T$ biến $\frac{T_n}{\sqrt{1 - t^2}}$ thành $U_{n-1}$ và biến $\sqrt{1 - t^2} \, U_{n-1}$ thành $-T_n$ (@prop:siec-chebyshev). Toán tử này biến không gian có trọng $\mathcal{L}$ lên chính nó, và hạt nhân được sinh bởi $\frac{1}{\sqrt{1 - t^2}}$ (@thm:siec-finite-hilbert).
- Với một hàm Hölder $f$, có đúng một nghiệm của $T\varphi = f$ bị chặn ở một đầu mút cho trước. Có một nghiệm bị chặn ở cả hai đầu mút khi và chỉ khi $\int \frac{f(t)}{\sqrt{1 - t^2}} \, dt = 0$ (@thm:siec-finite-hilbert). Với một cánh cong, điều này cho lực nâng bằng một tích phân (@eq:siec-wing-lift).
- Toán tử lôgarit $L$ biến $\frac{T_n}{\sqrt{1 - t^2}}$ thành $\frac1n T_n$ với $n \ge 1$ và thành $\log 2$ với $n = 0$ (@prop:siec-log-chebyshev). Phương trình Symm trên một khoảng có độ dài $\ell$ có đúng một nghiệm với mỗi vế phải khi và chỉ khi $\ell \ne 4$ (@thm:siec-symm). Dung lượng của khoảng này là $\frac\ell4$.
- Trên một đường cong kín, $S_0$ biến $L^2(\Gamma)$ lên $H^1(\Gamma)$ khi và chỉ khi dung lượng khác 1 (@thm:siec-symm-curve).
- Một tích phân phần hữu hạn với nhân $\frac{1}{(t - x)^2}$ là đạo hàm của một giá trị chính. Toán tử $N$ biến $\sqrt{1 - t^2} \, U_n$ thành $-(n + 1)U_n$, và phương trình của toán tử này có đúng một nghiệm bằng 0 ở các đầu mút (@prop:siec-hypersingular). Một vết nứt dưới một áp suất hằng mở ra thành một elip, và ứng suất ở phía trước đầu vết nứt tăng như nghịch đảo của căn bậc hai của khoảng cách (@ex:siec-crack).
- Mỗi phương trình trong ba phương trình trên khoảng đều giải được bằng một chương trình vài dòng (@alg:siec-airfoil, @alg:siec-symm, @alg:siec-crack).

| Phương trình | Số hằng số tự do | Số điều kiện đối với $f$ |
| --- | --- | --- |
| Đường cong kín, $a\varphi + bS\varphi = f$ và các hằng số có $a^2 \ne b^2$ | 0 | 0 |
| Cũng phương trình ấy với các hàm $a$, $b$, và với $K$ | $\dim \ker A$ | $\dim \ker A^{\mathsf T}$ |
| Khoảng, $T\varphi = f$ trong $\mathcal{L}$ | 1 | 0 |
| Khoảng, $T\varphi = f$, bị chặn ở một đầu mút cho trước, $f$ Hölder | 0 | 0 |
| Khoảng, $T\varphi = f$, bị chặn ở cả hai đầu mút, $f$ Hölder | 0 | 1 |
| Khoảng, $L\varphi = f$ với $\ell \ne 4$, $f$ như trong @eq:siec-symm-data | 0 | 0 |
| Khoảng, $L\varphi = f$ với $\ell = 4$, $f$ như trong @eq:siec-symm-data | 1 | 1 |
| Khoảng, $N\varphi = f$ với $\varphi(\pm 1) = 0$, $f$ Hölder | 0 | 0 |

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\alpha$ | trong bài toán về cánh, góc giữa tấm phẳng và dòng khí có tốc độ $U$; ở những chỗ khác, một số mũ Hölder | @sec:siec-opening |
| $\gamma(x)$ | cường độ của lớp xoáy trên cánh | @sec:siec-opening |
| $C_L$ | hệ số lực nâng | @sec:siec-opening |
| $S$ | toán tử Cauchy kỳ dị của Chương 6, với $S^2 = I$ trên một đường cong kín | @sec:siec-constant |
| $\mathcal{H}h$, $M$ | toán tử có nhân $\frac{1}{2\pi}\cot\frac{\sigma - s}{2}$ áp dụng cho $h$, và giá trị trung bình của một hàm trên một chu kỳ | @sec:siec-constant |
| $[a, S]$ | hoán tử $aS - Sa$ | @sec:siec-regularizer |
| $K$, $k$ | một toán tử tích phân và nhân kỳ dị yếu của nó | @sec:siec-regularizer |
| $A$, $B$ | toán tử $aI + bS + K$ và toán tử chính quy hóa của nó | @sec:siec-regularizer |
| $A^{\mathsf T}$ | toán tử chuyển vị đối với phép ghép cặp $\int_\Gamma \varphi\psi \, dt$ | @sec:siec-solvability |
| $\theta(t)$ | trên một đường cong, vectơ tiếp tuyến đơn vị tại $t$, viết dưới dạng một số phức | @sec:siec-regularizer |
| $T$ | biến đổi Hilbert hữu hạn, $\frac1\pi \operatorname{PV} \int_{-1}^1 \frac{\varphi(t)}{t - x} \, dt$ | @sec:siec-interval |
| $T_n$, $U_n$ | các đa thức Chebyshev loại một và loại hai | @sec:siec-interval |
| $\mathcal{L}$ | các hàm có $\int_{-1}^1 \lvert\varphi\rvert^2 \sqrt{1 - t^2} \, dt < \infty$ | @sec:siec-interval |
| $L$ | toán tử lôgarit, $-\frac1\pi \int_{-1}^1 \log\lvert x - t\rvert \, \varphi(t) \, dt$ | @sec:siec-logarithm |
| $J$, $h$, $\ell$ | một khoảng, nửa độ dài và độ dài của nó | @sec:siec-logarithm |
| $S_0$, $c(\Gamma)$ | toán tử lôgarit của Chương 5 trên $\Gamma$, và dung lượng | @sec:siec-logarithm |
| $H^1(\Gamma)$ | các hàm trên $\Gamma$ có $\sum (1 + n^2) \lvert \hat f_n \rvert^2 < \infty$ | @sec:siec-logarithm |
| $\operatorname{FP}$ | phần hữu hạn của một tích phân phân kỳ | @sec:siec-hypersingular |
| $\mathcal{D}$ | các hàm có $\varphi(\pm 1) = 0$ và $\varphi' \in \mathcal{L}$, với $\varphi'$ liên tục Hölder địa phương | @sec:siec-hypersingular |
| $N$ | toán tử $\frac1\pi \operatorname{FP} \int_{-1}^1 \frac{\varphi(t)}{(t - x)^2} \, dt$ | @sec:siec-hypersingular |
| $\delta$, $\sigma$, $p$, $\kappa$ | độ mở của vết nứt, ứng suất, áp suất và một hằng số của vật liệu | @sec:siec-hypersingular |
