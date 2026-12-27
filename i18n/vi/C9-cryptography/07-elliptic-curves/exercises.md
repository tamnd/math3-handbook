---
title: "Bài tập"
source: content/C9-cryptography/07-elliptic-curves/exercises.md
source_hash: "3f572a29"
translator: agent
reviewed_by: ""
---

::: exercise exr:eccp-double {level=1}
Kiểm tra bằng tay rằng điểm $G = (2, 166)$ nằm trên đường cong nguyên tố $y^2 = x^3 - 3x + 41$ trên $\mathbb{F}_{1019}$. Sau đó tính $2G$ bằng công thức tiếp tuyến của @eq:glaw-short-add. Tìm nghịch đảo của $2 \cdot 166$ modulo 1019 bằng thuật toán Euclid mở rộng, và kiểm tra rằng kết quả $(974, 532)$ nằm trên đường cong.
:::

::: exercise exr:eccp-edwards-identity {level=1}
Cho $E_d$ là một đường cong Edwards như trong @def:eccp-edwards. Chỉ dùng @eq:eccp-edwards-add, hãy chỉ ra rằng $(0, 1) + P = P$ và $(x, y) + (-x, y) = (0, 1)$ với mọi điểm $P = (x, y)$ của $E_d$. Sau đó chỉ ra rằng $(0, -1)$ là điểm duy nhất có cấp 2.
:::

::: exercise exr:eccp-degree-1021 {level=1}
Chỉ ra rằng bậc nhúng của đường cong nguyên tố $y^2 = x^3 - 3x + 41$ trên $\mathbb{F}_{1019}$ đối với $n = 1021$ là 340, như @sec:eccp-mov đã nói. Dùng $1019 \equiv -2 \pmod{1021}$, phân tích $1020 = 2^2 \cdot 3 \cdot 5 \cdot 17$, và phương pháp bình phương lặp. Bạn cần tính những lũy thừa nào của $-2$?
:::

::: exercise exr:eccp-invalid-count {level=2}
Trong @alg:eccp-invalid-curve, các lần tìm kiếm ở bước 3 tốn ít hơn $\ell_1 + \dots + \ell_r$ phép cộng. (a) Với đường cong nguyên tố, với $n = 1021$, hãy chỉ ra rằng mọi tập các số nguyên tố khác nhau có tích ít nhất là 1021 đều có tổng ít nhất là 26, và tìm tập đạt tổng 26. (b) @ex:eccp-invalid-curve cũng dùng một điểm duy nhất có cấp $1001 < 1021$. Giải thích vì sao điểm này đủ để tìm $k$.
:::

::: exercise exr:eccp-montgomery-proof {level=2}
Chứng minh phần 2 của @prop:eccp-montgomery-form. Đặt $f(u) = u^3 + Au^2 + u$, và cho $P = (u_1, v_1)$ và $Q = (u_2, v_2)$. (a) Chỉ ra rằng $u(P \pm Q) = (S \mp 2Bv_1v_2)/(u_1 - u_2)^2$ với $S = f(u_1) + f(u_2) - (A + u_1 + u_2)(u_1 - u_2)^2$. (b) Chỉ ra rằng $S = (u_1 + u_2)(u_1u_2 + 1) + 2Au_1u_2$ và $S^2 - 4f(u_1)f(u_2) = (u_1 - u_2)^2(u_1u_2 - 1)^2$, và suy ra @eq:eccp-xadd. (c) Chứng minh công thức cho $u(2P)$. (d) Kiểm tra cả hai công thức bằng các số của @fig:eccp-ladder.
:::

::: exercise exr:eccp-supersingular-proof {level=2}
Chứng minh @prop:eccp-supersingular-degree. Dùng cận Hasse (@thm:ecff-hasse) để chỉ ra rằng vết bằng 0. Sau đó chỉ ra rằng một số nguyên tố $n > 2$ với $n \mid p + 1$ thì khác $p$, không chia hết $p - 1$, và chia hết $p^2 - 1$.
:::

::: exercise exr:eccp-ddh-pairing {level=2}
Cho $\langle P \rangle$ có cấp nguyên tố $n$, với một cặp ghép biến đổi $\hat{e}$ sao cho $\hat{e}(P, P)$ có cấp $n$. Viết ra bộ phân biệt $\mathcal{D}$ trả về 1 khi @eq:eccp-ddh-test đúng. Tính xác suất để bộ phân biệt cho kết quả 1 trên một bộ ba Diffie-Hellman và trên một bộ ba ngẫu nhiên, như trong @def:dlgc-ddh, và chỉ ra rằng lợi thế của bộ phân biệt là $1 - 1/n$. Bộ phân biệt tính bao nhiêu cặp ghép?
:::

::: exercise exr:eccp-joux-proof {level=2}
Chứng minh @prop:eccp-joux. Với phần 2, hãy mô tả thuật toán cho bài toán song tuyến tính, và giải thích vì sao đầu vào của thuật toán có đúng phân phối của những gì kẻ nghe lén thấy.
:::

::: exercise exr:eccp-bf-malleable {level=2}
(a) Chỉ ra rằng hệ mã hóa của @eq:eccp-bf không an toàn trong một trò chơi mà kẻ tấn công còn được hỏi bản giải mã của mọi bản mã khác $c^*$ dưới tên $id^*$. Nêu một kẻ tấn công có lợi thế $\frac12$. (b) Trong @ex:eccp-ibe, Bob đọc được thông điệp nào từ $(U, \texttt{5439})$? (c) Chỉ ra rằng cơ quan cấp khóa có thể giải mã mọi bản mã $(U, V)$ gửi tới bất kỳ tên nào chỉ với khóa chủ $s$ của mình, mà không cần tính $d_{id}$ trước.
:::

::: exercise exr:eccp-square-d {level=3}
Cho $p > 3$ và cho $d = c^2$ là một số chính phương khác 0 trong $\mathbb{F}_p$ với $d \ne 1$. (a) Cho $(x_1, y_1) \in E_d(\mathbb{F}_p)$ với $x_1y_1 \ne 0$. Chỉ ra rằng điểm $(x_2, y_2) = (1/(cy_1), -1/(cx_1))$ nằm trên $E_d$ và $dx_1x_2y_1y_2 = -1$, nên mẫu số thứ nhất của @eq:eccp-edwards-add bằng 0. (b) Tìm một điểm thứ hai làm cho mẫu số còn lại bằng 0. (c) Với $p = 1019$, $d = 4$ và $(x_1, y_1) = (2, 605)$, hãy tính cả hai điểm. (d) Chứng minh phần 1 của @thm:eccp-edwards-complete hỏng ở chỗ nào với giá trị $d$ này?
:::

::: exercise exr:eccp-glv-proof {level=3}
Chứng minh khẳng định thứ nhất của phần 3 của @prop:eccp-glv. Cho $\Lambda$ là dàn của @sec:eccp-endomorphisms, có chỉ số $n$ trong $\mathbb{Z}^2$. (a) Gọi $v_1$ là một vectơ khác 0 ngắn nhất của $\Lambda$, và gọi $v_2$ là một vectơ ngắn nhất của $\Lambda$ không phải là bội của $v_1$. Chỉ ra rằng $2\lvert v_1 \cdot v_2 \rvert \le \lvert v_1 \rvert^2$ và hai vectơ $v_1, v_2$ là một cơ sở của $\Lambda$. Suy ra $\lvert v_1 \rvert \lvert v_2 \rvert \le 2n/\sqrt{3}$. (b) Với $(a, b) \in \Lambda$, chỉ ra rằng $n$ chia hết $a^2 - ab + b^2$, và suy ra $\lvert v_1 \rvert^2 \ge 2n/3$. (c) Kết luận rằng phép làm tròn của @sec:eccp-endomorphisms cho $\lvert k_1 \rvert, \lvert k_2 \rvert \le \sqrt{2n}$.
:::

::: exercise exr:eccp-modified-pairing-proof {level=3}
Chứng minh @prop:eccp-modified-pairing. (a) Chỉ ra rằng $\phi$ biến $E(\mathbb{F}_{p^2})$ vào chính nó, bảo toàn luật nhóm, và thỏa mãn $\phi(\phi(R)) = -R$. (b) Chỉ ra rằng $\phi(P) \notin E(\mathbb{F}_p)$, rằng $n \ne p$ và $n \nmid p - 1$, và suy ra $\phi$ là một ánh xạ biến dạng cho $P$. (c) Chứng minh rằng $\hat{e}$ song tuyến tính và đối xứng, rằng $\hat{e}(P, P)$ có cấp $n$, và rằng các giá trị của $\hat{e}$ nằm trong $\mathbb{F}_{p^2}$.
:::

::: exercise exr:eccp-degree-count {level=3}
Cho $p \ge 225$ là một số nguyên tố. (a) Chỉ ra rằng số $n_{\min} = p + 1 - 2\sqrt{p}$ thỏa mãn $n_{\min}^{k + 1} > p^k$ với $1 \le k \le 6$. Dùng $n_{\min} = (\sqrt{p} - 1)^2$ và bất đẳng thức Bernoulli. (b) Suy ra rằng có nhiều nhất là 20 số nguyên tố $n \ne p$ trong khoảng Hasse có bậc nhúng không vượt quá 6. Chỉ ra rằng bậc 1 không cho số nào. (c) Với $p = 1019$, chương trình phân tích $p^k - 1$ thành thừa số với $k \le 6$. Lần lượt, các phân tích là $2 \cdot 509$, $2^3 \cdot 3 \cdot 5 \cdot 17 \cdot 509$, $2 \cdot 7 \cdot 509 \cdot 148483$, $2^4 \cdot 3 \cdot 5 \cdot 13 \cdot 17 \cdot 509 \cdot 39937$, $2 \cdot 71 \cdot 509 \cdot 1301 \cdot 11683891$ và $2^3 \cdot 3^2 \cdot 5 \cdot 7 \cdot 17 \cdot 19 \cdot 509 \cdot 18199 \cdot 148483$. Có bao nhiêu số nguyên tố của khoảng Hasse có bậc không vượt quá 6? So sánh với @fig:eccp-degrees.
:::

::: exercise exr:eccp-cgl-mirror {level=3}
Cho $p \equiv 3 \pmod 4$ và $E_0 : y^2 = x^3 - x$, với các đường đi như trong @alg:eccp-cgl. (a) Chỉ ra rằng hạt nhân của đường đi của một xâu có độ dài $s$ là một nhóm con cyclic cấp $2^s$ có điểm cấp 2 là $(1, 0)$ hoặc $(-1, 0)$. (b) Chỉ ra rằng với một điểm cấp 2 cho trước, $E_0[2^s]$ có đúng $2^{s - 1}$ nhóm con cyclic cấp $2^s$ chứa điểm đó. (c) Suy ra rằng các đường đi độ dài $s$ cho tất cả $2^s$ nhóm con như vậy, mỗi nhóm con đúng một lần. (d) Chứng minh rằng với mọi xâu $w$ có một xâu $w'$ cùng độ dài sao cho $H(0w) = H(1w')$.
:::

::: exercise exr:eccp-sidh-torsion {level=3}
Cho $E$ là một đường cong eliptic trên $\mathbb{F}_{p^2}$, cho $\alpha : E \to E_A$ là một đẳng giống tách được bậc $D$, và cho $N$ nguyên tố cùng nhau với $D$ và với $p$. Cho $P_B, Q_B$ là một cơ sở của $E[N]$. (a) Chỉ ra rằng $\alpha$ là đơn ánh trên $E[N]$, rằng hai điểm $\alpha(P_B), \alpha(Q_B)$ là một cơ sở của $E_A[N]$, và rằng hai điểm này xác định $\alpha$ trên toàn bộ $E[N]$. (b) Chỉ ra rằng $e_N(\alpha(P_B), \alpha(Q_B)) = e_N(P_B, Q_B)^D$. (c) Cho $\alpha' : E \to E_A$ là một đẳng giống bậc $D$ trùng với $\alpha$ trên $E[N]$. Chỉ ra rằng $\alpha' = \alpha$ nếu $N^2 > 4D$. (d) Phần (c) nói gì về dữ liệu công khai của SIDH trong @sec:eccp-isogenies, và phần (c) không nói gì?
:::

::: exercise exr:eccp-fermat-quotient {level=4 source=smart1999}
Tấn công của @alg:eccp-smart chuyển một lôgarit từ một nhóm cấp $p$ vào nhóm cộng của $\mathbb{F}_p$. Bài tập này hỏi vì sao cùng ý tưởng đó thất bại với nhóm $\mathbb{F}_p^\times$. (a) Với một số nguyên $a$ nguyên tố cùng nhau với $p$, đặt $q(a) = (a^{p - 1} - 1)/p \bmod p$. Chỉ ra rằng $q$ chỉ phụ thuộc vào $a$ modulo $p^2$ và $q(ab) \equiv q(a) + q(b) \pmod p$. (b) Chỉ ra rằng $q(a + pc) \equiv q(a) - c/a \pmod p$. Vậy $q$ không xác định một ánh xạ trên $\mathbb{F}_p^\times$. (c) Giải thích sự khác biệt với @thm:eccp-anomalous. Chỉ ra rằng $\psi_P$ không phụ thuộc vào cách chọn phép nâng của $\tilde{P}$ trên một đường cong nâng cố định. Chỉ ra bước dùng đến cấp $p$ của nhóm, và chỉ ra bước tương ứng với $\mathbb{F}_p^\times$, nơi cấp $p - 1$ không làm được điều tương tự. (d) Chỉ ra rằng mọi đồng cấu từ $\mathbb{F}_p^\times$ vào nhóm cộng của $\mathbb{F}_p$ đều bằng 0.
:::

::: exercise exr:eccp-anomalous-compute {level=2 compute=true}
Trên đường cong dị thường $y^2 = x^3 + 5x + 33$ trên $\mathbb{F}_{1019}$, lấy $\tilde{P} = (2, 207)$ và $\tilde{Q} = (529, 515)$. Với kiểu `Curve` của gói `curves` và môđun $1019^2$, hãy làm theo @ex:eccp-anomalous: nâng cả hai điểm bằng cùng các số nguyên, tính $A$, $B$, $S = 1018P$ và $T = 1018Q$ modulo $1019^2$, rồi tính $\psi_P$, $\psi_Q$ và $k$. Kiểm tra $k$ bằng `Mul`. Sau đó giải thích vì sao $\psi_P$ không phải là giá trị 364 của @ex:eccp-anomalous, mặc dù $\tilde{P}$ là cùng một điểm.
:::

::: exercise exr:eccp-lean {level=2 lean=true}
Một nhóm có cấp nguyên tố là nhóm cyclic, nên mọi điểm $G \ne O$ của đường cong nguyên tố đều sinh ra nhóm của đường cong. Hãy chứng minh điều này trong Lean cho một đường cong có nhóm các điểm gồm 1021 phần tử. Mathlib định nghĩa các điểm của một đường cong Weierstrass afin là `W.Point`, với một cấu trúc nhóm cộng. Mathlib cũng có `isAddCyclic_of_prime_card`, định lý này cần tính nguyên tố của 1021, cho dưới dạng một instance của `Fact (Nat.Prime 1021)`.

```lean
example {F : Type*} [Field F] [DecidableEq F] (W : WeierstrassCurve.Affine F)
    (h : Nat.card W.Point = 1021) : IsAddCyclic W.Point := by
  sorry
```
:::
