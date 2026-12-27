---
title: "Tóm tắt"
source: content/C9-cryptography/10-learning-with-errors/summary.md
source_hash: "650067d6"
translator: agent
reviewed_by: ""
---

- Một dàn là tập các tổ hợp nguyên của các vectơ độc lập (@def:latw-lattice). Hai cơ sở của cùng một dàn sai khác nhau một ma trận nguyên có định thức $\pm 1$, nên $\det L$ là thể tích của mọi ô (@prop:latw-bases). Dàn xuyên suốt $y \equiv 3x \pmod{11}$ có cơ sở tốt $(1, 3)$, $(3, -2)$ và cơ sở xấu $(23, 14)$, $(37, 23)$. Dàn đối ngẫu của nó có cơ sở $\frac{1}{11}(3, -1)$, $\frac{1}{11}(2, 3)$ (@def:latw-dual, @ex:latw-dual).
- Định lý Minkowski cho một vectơ khác không của dàn có độ dài không vượt quá $\sqrt n\, (\det L)^{1/n}$ (@cor:latw-shortest). Định lý chứng minh sự tồn tại và không cho thuật toán nào. Các bài toán SVP, CVP, GapSVP, SIVP và BDD đòi tìm các vectơ ngắn hoặc gần, sai khác không quá một thừa số $\gamma$ (@def:latw-problems).
- LLL rút gọn một cơ sở trong thời gian đa thức. Vectơ đầu tiên của cơ sở rút gọn có độ dài không vượt quá $2^{(n-1)/2} \lambda_1(L)$ (@alg:latw-lll, @thm:latw-lll). Thuật toán mặt phẳng gần nhất tìm một điểm của dàn cách điểm đích không quá $\frac12 \sqrt{\sum_i \lvert b_i^* \rvert^2}$ (@prop:latw-babai). Với một cơ sở xấu, cả hai thuật toán đều thất bại.
- Các chữ ký có số dùng một lần nhỏ hơn $K \ll N$ cho một dàn mà khóa nằm trong một vectơ ngắn của nó (@prop:latw-nonce-attack). Với đường cong đồ chơi có $N = 1021$ và $K = 256$, bảy chữ ký cho ra khóa trong hơn 95 phần trăm số lần thử (@ex:latw-nonce).
- SIS đòi tìm một $z$ ngắn khác không với $Az \equiv 0 \pmod q$ (@def:latw-sis). Khi đó ánh xạ $z \mapsto Az \bmod q$ là một hàm băm có tính kháng va chạm (@prop:latw-ajtai-hash). Định lý Ajtai nối SIS trên các ma trận ngẫu nhiên với SIVP trên mọi dàn (@thm:latw-ajtai).
- LWE giấu $s$ trong $b = sA + e \bmod q$ với các lỗi nhỏ $e$ (@def:latw-lwe). Với một số nguyên tố $q$ có độ lớn đa thức, dạng tìm kiếm và dạng quyết định của bài toán tương đương nhau (@thm:latw-search-decision). Bí mật có thể được rút từ phân phối lỗi (@prop:latw-normal-form). LWE là BDD trong dàn $\Lambda_q(A)$ (@prop:latw-primal).
- Lược đồ của Regev mã hóa một bit $\mu$ thành $(Ax^{T}, \langle b, x \rangle + \mu \frac{q-1}{2})$ (@def:latw-regev). Lược đồ giải mã đúng khi nhiễu $E = \langle e, x \rangle$ thỏa mãn $\lvert E \rvert < \frac{q}{4} - \frac12$ (@prop:latw-regev-correct). Bổ đề băm phần dư làm cho một tổng tập con ngẫu nhiên gần như đều (@lem:latw-leftover-hash). Vậy lược đồ an toàn trước tấn công chọn bản rõ khi dạng quyết định của LWE là khó (@thm:latw-regev-secure).
- Phân phối Gauss rời rạc $D_{L + c, s}$ gán cho mỗi điểm của một lớp kề trọng số $\rho_s(x)$ (@def:latw-discrete-gaussian). Theo công thức Poisson, khi $s \ge \eta_\varepsilon(L)$, mọi lớp kề có khối lượng $\rho_s(L + c) = (1 \pm \varepsilon)\, s^n / \det L$ (@prop:latw-poisson, @def:latw-smoothing, @lem:latw-smoothing). Với $\mathbb{Z}$, sai số là $0.0864$ tại $s = 1$ và $6.97 \cdot 10^{-6}$ tại $s = 2$.
- Với các mẫu của $D_{L, r}$, một thuật toán giải LWE giải được BDD trong $L^*$ (@prop:latw-bdd-lwe). Một bước lượng tử biến các câu trả lời của BDD thành các mẫu hẹp hơn (@prop:latw-quantum-step). Phép lặp kết thúc ở các vectơ ngắn (@alg:latw-iteration). Vậy dạng tìm kiếm của LWE với các lỗi Gauss có độ rộng $\alpha q > 2\sqrt n$ khó như GapSVP và SIVP với một thừa số cỡ $n/\alpha$, đối với các thuật toán lượng tử (@thm:latw-regev-worst-case). Peikert loại bỏ bước lượng tử cho GapSVP, với một môđun lớn (@thm:latw-peikert).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L$, $B$ | một dàn và một cơ sở của dàn, với các vectơ cơ sở là các hàng của $B$ | @sec:latw-opening |
| $\det L$ | định thức của một dàn có hạng đầy đủ, bằng $\lvert \det B \rvert$ | @sec:latw-opening |
| $\mathcal{P}(B)$ | ô $\{ t_1 b_1 + \cdots + t_n b_n : 0 \le t_i < 1 \}$ | @sec:latw-opening |
| $L^*$ | dàn đối ngẫu | @sec:latw-opening |
| $\lambda_i(L)$ | cực tiểu liên tiếp thứ $i$ | @sec:latw-minkowski |
| $\operatorname{dist}(t, L)$ | khoảng cách nhỏ nhất từ $t$ đến một điểm của $L$ | @sec:latw-minkowski |
| $\mathrm{SVP}_\gamma$, $\mathrm{CVP}_\gamma$, $\mathrm{GapSVP}_\gamma$, $\mathrm{SIVP}_\gamma$ | các bài toán dàn với thừa số $\gamma$ | @sec:latw-minkowski |
| $\mathrm{BDD}_d$ | bài toán giải mã khoảng cách bị chặn với khoảng cách $d$ | @sec:latw-minkowski |
| $b_i^*$, $\mu_{ij}$ | các vectơ Gram-Schmidt và các hệ số Gram-Schmidt của một cơ sở | @sec:latw-lll |
| $\delta$ | tham số của điều kiện Lovász, ở đây bằng $\frac34$ | @sec:latw-lll |
| $\Lambda_q^{\perp}(A)$ | dàn $\{ z \in \mathbb{Z}^m : Az \equiv 0 \pmod q \}$ | @sec:latw-sis |
| $\mathrm{SIS}_{n, q, \beta, m}$ | bài toán nghiệm nguyên ngắn | @sec:latw-sis |
| $\chi$ | phân phối của các lỗi | @sec:latw-lwe |
| $\mathrm{LWE}_{n, q, \chi, m}$ | học với lỗi | @sec:latw-lwe |
| $\Lambda_q(A)$ | dàn $\{ y \in \mathbb{Z}^m : y \equiv sA \pmod q \}$ | @sec:latw-lwe |
| $(u, v)$ | một bản mã của lược đồ của Regev | @sec:latw-regev |
| $\rho_s(x)$, $\rho_s(S)$ | hàm Gauss $e^{-\pi \lvert x \rvert^2 / s^2}$ và tổng của nó trên $S$ | @sec:latw-gaussian |
| $D_{L + c, s}$ | phân phối Gauss rời rạc trên lớp kề $L + c$ | @sec:latw-gaussian |
| $\eta_\varepsilon(L)$ | tham số làm trơn | @sec:latw-gaussian |
| $\bar\Psi_\alpha$ | phân phối lỗi chuẩn đã làm tròn, có độ rộng $\alpha q$ | @sec:latw-worst-case |
| $\mathrm{DGS}_\varphi$ | bài toán lấy mẫu $D_{L, r}$ với $r > \varphi(L)$ | @sec:latw-worst-case |
