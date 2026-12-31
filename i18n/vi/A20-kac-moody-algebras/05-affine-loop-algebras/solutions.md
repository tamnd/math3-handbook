---
title: "Lời giải"
source: content/A20-kac-moody-algebras/05-affine-loop-algebras/solutions.md
source_hash: "3b1233d8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:afla-opening

1. Với $e_0 = tf$ và $e_1 = e$: $[e_0, e_1] = t[f, e] = -th$. Khi đó $[e_0, -th] = -t^2[f, h] = -2t^2 f$, và $[e_0, -2t^2 f] = -2t^3[f, f] = 0$. Móc cuối cùng là hệ thức $(\operatorname{ad} e_0)^{1 - a_{01}} e_1 = 0$ với $a_{01} = -2$.
2. $[h_2, h_{-2}] = 2 \cdot 2\,K = 4K$, và $[e_{-1}, f_1] = h_0 + (-1)K = h_0 - K$.
:::

::: answer chk:afla-extensions

1. Tổng theo các hoán vị vòng quanh của $\mu([[x, y], z])$ là $\mu$ của tổng theo các hoán vị vòng quanh của $[[x, y], z]$, và tổng này bằng $0$ theo đồng nhất thức Jacobi. Ngoài ra $\mu([x, x]) = 0$.
2. Mọi móc đều bằng $0$. Vậy mọi ánh xạ song tuyến tính thay phiên đều là một 2-đối chu trình, và đối bờ duy nhất là $0$. Các ánh xạ thay phiên trên $\mathbb{C}^3$ lập thành một không gian có số chiều $\binom{3}{2} = 3$, nên $\dim H^2(L, \mathbb{C}) = 3$.
:::

::: answer chk:afla-loop

1. Theo @eq:afla-psi, chỉ các cặp $(th, t^{-1}h)$ và $(t^{-2}e, t^2 f)$ đóng góp. Giá trị là $1 \cdot \operatorname{tr}(h^2) + (-2)\operatorname{tr}(ef) = 2 - 2 = 0$.
2. Với mỗi $x$, $[tx, t^{-1}x] = [x, x] = 0$, và $\psi(tx, t^{-1}x) = (x \mid x) = \operatorname{tr}(x^2)$. Lập luận dùng được khi và chỉ khi $\operatorname{tr}(x^2) \ne 0$. Với $x \in \mathfrak{sl}_2$, ta có $x^2 = -\det(x)\,1$, nên $\operatorname{tr}(x^2) = -2\det x$. Vậy lập luận dùng được khi và chỉ khi $\det x \ne 0$. Với $x = e$, lập luận không dùng được, vì $\operatorname{tr}(e^2) = 0$.
:::

::: answer chk:afla-realization

1. Lấy $F_0 = E_{13}$, vì $\operatorname{tr}(E_{31}E_{13}) = \operatorname{tr}(E_{33}) = 1$. Khi đó $[e_0, f_0] = [E_{31}, E_{13}] + K = E_{33} - E_{11} + K = K - \theta^\vee$, với $\theta^\vee = E_{11} - E_{33}$.
2. Nếu $tx \in \mathfrak{g}'$ và $y \in \dot{\mathfrak{g}}$, thì $t^0 y \in \mathfrak{g}'$ và $[t^0 y, tx] = t[y, x]$ không có số hạng theo $K$. Vậy $[y, x] \in V_1$, và $V_1$ là một iđêan. Điều này dùng việc $\mathfrak{g}'$ là một đại số con chứa $t^0\dot{\mathfrak{g}}$. Một không gian con $I$ không nhất thiết ổn định dưới các móc. Chẳng hạn, $I = \mathbb{C}\,tx$ với $x \ne 0$ cho $\mathbb{C}x$, mà $\mathbb{C}x$ không phải là một iđêan của đại số đơn $\dot{\mathfrak{g}}$.
:::

::: answer chk:afla-roots

1. Ở đây $\delta = \alpha_0 + \alpha_1 + \alpha_2$, nên $-\alpha_1 + 2\delta = 2\alpha_0 + \alpha_1 + 2\alpha_2$. Mọi hệ số đều dương, nên nó là một nghiệm dương. Nó là một nghiệm theo @prop:afla-roots.
2. Với $A_1^{(1)}$, dạng chuẩn hóa có $(\alpha_0 \mid \alpha_0) = (\alpha_1 \mid \alpha_1) = 2$ và $(\alpha_0 \mid \alpha_1) = -2$. Vậy giá trị là $2 + 2 - 4 = 0$. Thật vậy, $\alpha_0 + \alpha_1 = \delta$ là một nghiệm, và theo @prop:afla-roots, bội của nó là $\ell = 1$.
:::

::: answer chk:afla-weights

1. Các đối nhãn là $(1, 1, 2)$, nên $\sum m_i\Lambda_i$ có mức $m_0 + m_1 + 2m_2$. Mức $3$ cho sáu trọng $3\Lambda_0$, $2\Lambda_0 + \Lambda_1$, $\Lambda_0 + 2\Lambda_1$, $3\Lambda_1$, $\Lambda_0 + \Lambda_2$ và $\Lambda_1 + \Lambda_2$.
2. Các đối nhãn của $C_2^{(1)}$ là $(1, 1, 1)$, nên $h^\vee = 3$. Theo @prop:afla-weights, $\rho = \dot\rho + 3\Lambda_0$, có mức $3$.
:::

::: answer chk:afla-twisted

1. $\sigma(E_{12} + E_{23}) = -E_{23} - E_{12}$ và $\sigma(E_{11} - 2E_{22} + E_{33}) = -E_{33} + 2E_{22} - E_{11}$. Cả hai vectơ đều được gửi đến số đối của chúng, nên chúng nằm trong $\mathfrak{g}_1$.
2. Vì $\alpha_1 = \delta - 2\alpha_0$, ta được $\alpha_0 + \alpha_1 = -\alpha_0 + \delta$, nên $w = -1$ và $n = 1$. Vectơ $t(E_{21} + E_{32})$ có trọng này.
:::

::: answer chk:afla-heisenberg

1. $[h_3, h_{-3}] = 2 \cdot 3\,K = 6K$ và $[h_3, h_{-2}] = 0$.
2. Phần tử $p(t)f$ tác động bằng $p(a)\,f \otimes 1 + p(b)\,1 \otimes f$. Lấy $p(t) = (t - b)/(a - b)$.
:::

::: answer chk:afla-next

1. Giả sử $V \ne 0$ hữu hạn chiều. Khi đó $2K = [h_1, h_{-1}]$ là một giao hoán tử, nên vết của nó trên $V$ bằng $0$. Nếu $K$ tác động bằng $1$, thì vết này bằng $2\dim V \ne 0$.
:::

## Bài tập

::: solution exr:afla-bracket-sl2
Trong cơ sở $e_n, f_n, h_n$ của @sec:afla-opening, $[e_2, f_{-2}] = h_0 + 2K$, $[h_1, e_{-1}] = 2t^0 e$ và $[e_1, e_{-1}] = t^0[e, e] = 0$.
:::

::: solution exr:afla-psi-alternating
Trên các vectơ cơ sở, $\psi(t^n y, t^m x) = n\,\delta_{n, -m}(y \mid x) = -m\,\delta_{m, -n}(x \mid y) = -\psi(t^m x, t^n y)$. Cả hai vế đều song tuyến tính, nên $\psi(b, a) = -\psi(a, b)$ với mọi $a, b$. Với $a = \sum_m t^m x_m$,
$$ \psi(a, a) = \sum_m m\,(x_m \mid x_{-m}) . $$
Các số hạng ứng với $m$ và $-m$ triệt tiêu nhau, vì dạng đối xứng. Vậy $\psi(a, a) = 0$.
:::

::: solution exr:afla-loop-centre
Cho $z = \sum_n t^n z_n$ là một phần tử tâm của $L\dot{\mathfrak{g}}$. Với $x \in \dot{\mathfrak{g}}$, $0 = [x, z] = \sum_n t^n[x, z_n]$. Vậy mỗi $z_n$ là một phần tử tâm của $\dot{\mathfrak{g}}$, và $z_n = 0$ vì $\dot{\mathfrak{g}}$ đơn. Trong $\hat L$, $\psi(t^0 x, b) = 0$ với mọi $b$, vì thừa số $m$ bằng $0$. Vậy cùng phép tính ấy cho thấy một phần tử tâm $z + cK$ có $z = 0$. Phần tử $K$ là phần tử tâm theo @eq:afla-hat-bracket. Vậy tâm của $\hat L$ là $\mathbb{C}K$.
:::

::: solution exr:afla-marks-sln
Trong $\mathfrak{sl}_n$, nghiệm cao nhất là $\theta = \varepsilon_1 - \varepsilon_n = \alpha_1 + \dots + \alpha_{n-1}$. Theo @prop:gcmx-highest-root, các nhãn là $a_0 = 1$ và $a_i = 1$. Ma trận của $A_{n-1}^{(1)}$ đối xứng, nên các đối nhãn là các nhãn, và $h^\vee = \sum_{i=0}^{n-1} a_i^\vee = n$. Đối nghiệm của $\varepsilon_1 - \varepsilon_n$ là $\theta^\vee = E_{11} - E_{nn}$, và $\alpha_0^\vee = K - \theta^\vee$ theo @thm:afla-realization.
:::

::: solution exr:afla-residue
Với $a = t^m x$ và $b = t^n y$, $(\tfrac{da}{dt} \mid b)_t = m\,t^{m+n-1}(x \mid y)$. Thặng dư của nó là $m\,\delta_{m, -n}(x \mid y)$, tức là @eq:afla-psi. Cả hai vế đều song tuyến tính, nên chúng bằng nhau ở mọi nơi.

Dạng $(\cdot \mid \cdot)_t$ đối xứng. Nó bất biến, $([a, b] \mid c)_t = (a \mid [b, c])_t$, vì dạng trên $\dot{\mathfrak{g}}$ bất biến. Viết $a'$ thay cho $\tfrac{da}{dt}$. Quy tắc $(pq)' = p'q + pq'$ cho $(a \mid b)_t' = (a' \mid b)_t + (a \mid b')_t$ và $[a, b]' = [a', b] + [a, b']$.

*Tính thay phiên.* $\psi(a, b) + \psi(b, a) = \operatorname{Res}\,((a \mid b)_t)' = 0$. Vậy $\psi(a, a) = 0$.

*Đồng nhất thức đối chu trình.* Theo tính bất biến,
$$ ([a', b] \mid c)_t = (a' \mid [b, c])_t, \qquad ([a, b'] \mid c)_t = (b' \mid [c, a])_t . $$
Vậy $\psi([a, b], c) = \psi(a, [b, c]) + \psi(b, [c, a]) = -\psi([b, c], a) - \psi([c, a], b)$. Đây chính là @eq:afla-cocycle.
:::

::: solution exr:afla-derived
Cho $\mathfrak{n}$ là đại số con sinh bởi các $e_i$ và $f_i$. Nó chứa $\alpha_i^\vee = [e_i, f_i]$. Các phần tử này với $i \ge 1$ có bao tuyến tính là $t^0\dot{\mathfrak{h}}$, và khi đó $\alpha_0^\vee = K - \theta^\vee$ cho $K \in \mathfrak{n}$. Vậy $\mathfrak{n}$ chứa $\dot{\mathfrak{h}}$ và các $e_i$, $f_i$ với $i \ge 1$, và theo @prop:dynk-serre-hold, nó chứa $t^0\dot{\mathfrak{g}}$.

Bây giờ lặp lại bước về tính sinh trong chứng minh của @thm:afla-realization, với $\mathfrak{n}$ thay cho $\mathfrak{g}'$. Bước đó chỉ dùng $t^0\dot{\mathfrak{g}}$, $e_0 = tE_0$ và $f_0 = t^{-1}F_0$, và không dùng $d$. Nó cho $t^n\dot{\mathfrak{g}} \subseteq \mathfrak{n}$ với mọi $n$. Vì $K \in \mathfrak{n}$, ta được $\mathfrak{n} = \hat L$.
:::

::: solution exr:afla-witt
*Phép suy dẫn.* Cả hai vế của quy tắc đều bằng $0$ khi có $K$ tham gia. Với $a = t^p x$ và $b = t^q y$,
$$ D_n[a, b] = (p + q)\,t^{p+q+n}[x, y] , $$
vì $D_n(K) = 0$. Ở vế kia,
$$ [D_n a, b] + [a, D_n b] = (p + q)\,t^{p+q+n}[x, y] + \big(p(p + n) + qp\big)\,\delta_{p+q+n, 0}\,(x \mid y)\,K . $$
Hệ số của $K$ là $p(p + q + n)\,\delta_{p+q+n, 0} = 0$. Vậy $D_n$ là một phép suy dẫn.

*Các móc.* Trên $t^p x$,
$$ [D_m, D_n](t^p x) = p(p + n)\,t^{p+m+n}x - p(p + m)\,t^{p+m+n}x = (n - m)\,p\,t^{p+m+n}x , $$
tức là $(n - m)D_{m+n}(t^p x)$. Cả hai vế đều bằng $0$ trên $K$. `TestWitt` kiểm tra cả hai khẳng định trên $\mathfrak{sl}_2$ với $|m|, |n|, |p| \le 3$. Lưu ý rằng $D_0$ là phép suy dẫn $d$.
:::

::: solution exr:afla-level-count
Theo @prop:afla-weights, modulo $\mathbb{C}\delta$, $P_+$ gồm các $\sum_i m_i\Lambda_i$ với mọi $m_i \in \mathbb{Z}_{\ge 0}$. Mọi đối nhãn của $A_{n-1}^{(1)}$ đều bằng $1$ (@exr:afla-marks-sln), nên mức là $m_0 + \dots + m_{n-1}$. Các bộ $n$ số trong $\mathbb{Z}_{\ge 0}$ có tổng $k$ tương ứng với các cách đặt $n - 1$ vạch ngăn vào $k + n - 1$ vị trí. Vậy có $\binom{k + n - 1}{n - 1}$ bộ như thế. Với $n = 3$ và $k = 2$, ta được $\binom{4}{2} = 6$ trọng $2\Lambda_0$, $2\Lambda_1$, $2\Lambda_2$, $\Lambda_0 + \Lambda_1$, $\Lambda_0 + \Lambda_2$ và $\Lambda_1 + \Lambda_2$. `TestCountLevel` kiểm tra công thức này.
:::

::: solution exr:afla-scale
Trong $\hat L_r$, móc là $[t^m x, t^n y] = t^{m+n}[x, y] + r\,m\,\delta_{m, -n}(x \mid y)K_r$. Ánh xạ tuyến tính $\varphi$ với $\varphi(t^n x) = t^n x$ và $\varphi(K_r) = K/r$ là song ánh. Nó gửi móc này đến $t^{m+n}[x, y] + m\,\delta_{m, -n}(x \mid y)K$, chính là móc của $\hat L$. Vì $K$ là phần tử tâm, $\varphi$ là một đẳng cấu.

Theo @eq:afla-finite-form, $[E_0, F_0] = (E_0 \mid F_0)\,\nu^{-1}(-\theta) = -(E_0 \mid F_0)\,\theta^\vee$. Vậy trong $\hat L_r$,
$$ [e_0, f_0] = (E_0 \mid F_0)\,(rK_r - \theta^\vee) . $$
Giá trị $(E_0 \mid F_0) = 1$ cho $rK_r - \theta^\vee$. Vậy phần tử tâm chính tắc của $\hat L_r$ là $rK_r$, và $\varphi$ gửi nó đến $K$.
:::

::: solution exr:afla-heisenberg-centre
Móc của $\mathfrak{s}$ là $[t^m h, t^n h'] = m\,\delta_{m, -n}(h \mid h')K$. Vậy các phần tử của $t^0\dot{\mathfrak{h}}$ và $K$ là các phần tử tâm. Cho $z = \sum_n t^n z_n + cK$ là một phần tử tâm, với $z_n \in \dot{\mathfrak{h}}$. Với $n \ne 0$ và $h \in \dot{\mathfrak{h}}$, $0 = [z, t^{-n}h] = n(z_n \mid h)K$. Dạng không suy biến trên $\dot{\mathfrak{h}}$ (@cor:rtsp-form-on-h), nên $z_n = 0$. Do đó tâm là $t^0\dot{\mathfrak{h}} \oplus \mathbb{C}K$.
:::

::: solution exr:afla-highest-dim-one
*$K$ tác động bằng $0$.* Phần tử $K$ là phần tử tâm và $Kv = \lambda(K)v$. Vì $v$ sinh ra $V$, $K$ tác động lên $V$ bằng $\lambda(K)$. Ngoài ra $K = \tfrac12[t\theta^\vee, t^{-1}\theta^\vee]$ là một giao hoán tử, nên vết của nó trên $V$ bằng $0$. Vậy $\lambda(K)\dim V = 0$, và $\lambda(K) = 0$.

*Mỗi $\lambda(\alpha_i^\vee)$ bằng $0$.* Cố định $i$, và đặt $\lambda_i = \lambda(\alpha_i^\vee)$. Các vectơ $e_i$, $f_i$, $\alpha_i^\vee$ thỏa các hệ thức của cơ sở chuẩn của $\mathfrak{sl}_2$. Bằng quy nạp theo $k$,
$$ e_i f_i^{k+1}v = (k + 1)(\lambda_i - k)\,f_i^k v . $$
Vì $V$ hữu hạn chiều, có một số $N \ge 0$ nhỏ nhất sao cho $f_i^{N+1}v = 0$. Khi đó $f_i^N v \ne 0$, và công thức với $k = N$ cho $\lambda_i = N$. Vậy $\lambda_i \in \mathbb{Z}_{\ge 0}$. Theo @prop:afla-form, $K = \sum_i a_i^\vee\alpha_i^\vee$ với mọi $a_i^\vee > 0$. Vậy $0 = \lambda(K) = \sum_i a_i^\vee\lambda_i$ buộc mọi $\lambda_i = 0$. Khi đó $N = 0$, tức là $f_i v = 0$.

*Kết luận.* Đường thẳng $\mathbb{C}v$ ổn định dưới $\mathfrak{h}$ và mọi $e_i$, $f_i$. Các phần tử này sinh ra $\hat{\mathfrak{g}}$ (@thm:afla-realization), nên $\mathbb{C}v$ là một môđun con. Vì $v$ sinh ra $V$, ta có $V = \mathbb{C}v$.
:::

::: solution exr:afla-window
`TestWindowH2` tính các không gian này bằng số học hữu tỉ chính xác. Với $s = 0$, thương có số chiều $1$, và với $s \ne 0$, thương có số chiều $0$. Điều này khớp với @thm:afla-cohomology: lớp của $\psi$ nằm ở tổng bậc $0$. Trong cửa sổ của chương trình, các đối chu trình có tổng bậc $0$ lập thành một không gian có số chiều $4$, và các đối bờ lập thành một không gian có số chiều $3$. Với mỗi $s \ne 0$, cả hai không gian đều có số chiều $3$.
:::

::: solution exr:afla-polynomial
Lặp lại chứng minh của @thm:afla-cohomology với mọi bậc trong $\mathbb{Z}_{\ge 0}$. Các Bước 1 đến 4 áp dụng được mà không cần thay đổi, vì $t^0\dot{\mathfrak{g}} \subseteq \dot{\mathfrak{g}}[t]$. Chúng cho một ánh xạ tuyến tính $\mu_0$ sao cho $\omega' = \omega + \mu_0 \circ [\cdot, \cdot]$ có
$$ \omega'(t^m y, t^n y') = c(m, n)\,(y \mid y') \qquad (m, n \ge 0) , $$
với $c(0, n) = 0$ và $c(n, m) = -c(m, n)$. Đồng nhất thức @eq:afla-degrees đúng với $m, n, p \ge 0$.

Cố định $s \ge 0$ và đặt $\varphi(k) = c(s - k, k)$ với $0 \le k \le s$. Khi đó $\varphi(0) = \varphi(s) = 0$, và $\varphi(m) + \varphi(n) + \varphi(p) = 0$ mỗi khi $m, n, p \ge 0$ và $m + n + p = s$. Với $p = 0$, ta được $\varphi(s - m) = -\varphi(m)$. Vậy $\varphi(m) + \varphi(n) = \varphi(m + n)$ khi $m + n \le s$. Bằng quy nạp, $\varphi(k) = k\varphi(1)$ với $0 \le k \le s$. Nếu $s \ge 1$, thì $0 = \varphi(s) = s\varphi(1)$, nên $\varphi = 0$. Nếu $s = 0$, thì $c(0, 0) = 0$. Vậy $\omega' = 0$, và $\omega = (-\mu_0) \circ [\cdot, \cdot]$ là một đối bờ.

Ở đây bậc $s = 0$ chỉ có cặp $(0, 0)$, nên không có chỗ cho $\psi$. Theo @prop:afla-extensions, mỗi mở rộng tâm tương đương với $\dot{\mathfrak{g}}[t] \oplus_0 Z$, tức là tổng trực tiếp của các đại số Lie.
:::

::: solution exr:afla-same-point
Trên $V(a) \otimes V(a)$, phần tử $t^n x$ tác động bằng $a^n(x \otimes 1 + 1 \otimes x)$, và $K$ tác động bằng $0$. Vậy một không gian con là một môđun con trên $\hat L$ khi và chỉ khi nó là một môđun con trên $\dot{\mathfrak{g}}$ của $V \otimes V$. Các tensor đối xứng $\operatorname{Sym}^2 V$ và các tensor thay phiên $\Lambda^2 V$ là các môđun con trên $\dot{\mathfrak{g}}$. Cả hai đều khác không khi $\dim V \ge 2$, và $V \otimes V$ là tổng trực tiếp của chúng. Vậy $V(a) \otimes V(a)$ khả quy.

Với $\mathfrak{sl}_2$, cùng lập luận ấy cho thấy $V(a) \otimes W(a)$ bất khả quy khi và chỉ khi $V \otimes W$ bất khả quy trên $\mathfrak{sl}_2$. Cho $V$, $W$ có các trọng cao nhất $m, n \ge 1$, với các vectơ trọng $v_m, v_{m-2}, \dots$ và $w_n, w_{n-2}, \dots$. Trọng $m + n$ của $V \otimes W$ có bội $1$, và trọng $m + n - 2$ có hai vectơ $v_{m-2} \otimes w_n$ và $v_m \otimes w_{n-2}$. Một môđun bất khả quy có trọng cao nhất $m + n$ có mọi bội bằng $1$. Vậy $V \otimes W$ khả quy.
:::

::: solution exr:afla-inner
*Ánh xạ.* Ta có $\mathfrak{g}_0 = \mathbb{C}h$ và $\mathfrak{g}_1 = \mathbb{C}e \oplus \mathbb{C}f$. Khi $n$ chạy qua các số lẻ, $(n + 1)/2$ và $(n - 1)/2$ chạy qua $\mathbb{Z}$. Vậy $\Phi$ là một song ánh tuyến tính.

*Các móc.* Với $m, n$ lẻ và với $2k$,
$$ [\Phi(t^m e), \Phi(t^n f)] = t^{(m+n)/2}h = \Phi(t^{m+n}h), \qquad [\Phi(t^{2k}h), \Phi(t^n e)] = 2t^{k+(n+1)/2}e = \Phi(2t^{2k+n}e) . $$
Móc với $f$ cũng như vậy, với $-2$, và các móc $[h, h]$, $[e, e]$, $[f, f]$ cho $0$ ở cả hai vế. Vậy $\Phi$ là một đồng cấu.

*Các đối chu trình.* Với $\operatorname{tr}(ef) = 1$ và $\operatorname{tr}(h^2) = 2$,
$$ \psi(\Phi(t^m e), \Phi(t^n f)) = \tfrac{m+1}{2}\,\delta_{m+n, 0} = \tfrac12 m\,\delta_{m+n, 0} + \mu(t^{m+n}h) . $$
Với cặp $t^{2k}h$, $t^{2j}h$, cả hai vế đều bằng $2k\,\delta_{k+j, 0}$, vì $\mu$ của $[h, h] = 0$ bằng $0$. Với các cặp vectơ cơ sở còn lại, cả hai vế đều bằng $0$, vì $\mu(t^j e) = \mu(t^j f) = 0$. Vậy đồng nhất thức đúng.

*Kết luận.* Cho $K'$ là phần tử tâm ứng với $\tfrac12\psi$, và đặt $\hat\Phi(a + cK') = \Phi(a) + (\mu(a) + c)K$. Khi đó
$$ \hat\Phi([a, b] + \tfrac12\psi(a, b)K') = \Phi([a, b]) + \psi(\Phi a, \Phi b)K = [\hat\Phi a, \hat\Phi b] . $$
Trên $\Phi(t^n x)$, phần tử $2d - \tfrac12 h$ tác động bằng $n$: với $x = e$, bậc là $(n + 1)/2$ và $[h, e] = 2e$; với $x = f$, bậc là $(n - 1)/2$ và $[h, f] = -2f$; và với $x = h$, bậc là $n/2$. Ngoài ra $\mu(d\,a) = 0$, vì $d$ triệt tiêu $t^0 h$. Vậy $d \mapsto 2d - \tfrac12 h$ mở rộng $\hat\Phi$ thành một đẳng cấu lên $\hat{\mathfrak{g}}$ của $\mathfrak{sl}_2$, đại số thể hiện $A_1^{(1)}$ theo @thm:afla-realization. `TestInnerTwist` kiểm tra đồng cấu và đồng nhất thức đối chu trình.
:::

::: solution exr:afla-lean
Một cách phát biểu móc, mà chúng tôi chưa biên dịch, là như sau.

```text
example (R L : Type*) [CommRing R] [LieRing L] [LieAlgebra R L]
    (m n : ℤ) (x y : L) :
    ⁅(AddMonoidAlgebra.single m (1 : R) ⊗ₜ[R] x : LieAlgebra.loopAlgebra R ℤ L),
      AddMonoidAlgebra.single n (1 : R) ⊗ₜ[R] y⁆ =
      AddMonoidAlgebra.single (m + n) (1 : R) ⊗ₜ[R] ⁅x, y⁆ := by
  rw [LieAlgebra.ExtendScalars.bracket_tmul, AddMonoidAlgebra.single_mul_single, one_mul]
```

Bổ đề `LieAlgebra.ExtendScalars.bracket_tmul` nói rằng $[s \otimes x, s' \otimes y] = ss' \otimes [x, y]$, và Mathlib chứng minh nó bằng `rfl`. Ở đây $t^m$ là `AddMonoidAlgebra.single m 1`. Cách dựng `LieAlgebra.LoopAlgebra.twoCocycleOfBilinear` nhận một dạng song tuyến tính `Φ` trên `L` với hai giả thiết: `Φ.lieInvariant L`, nói rằng `Φ` bất biến, và `Φ.IsSymm`, nói rằng nó đối xứng.
:::
