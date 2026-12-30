---
title: "Đại số con Heisenberg và các môđun lấy giá trị"
source: content/A20-kac-moody-algebras/05-affine-loop-algebras/08-afla-heisenberg.md
source_hash: "a2dd3daa"
translator: agent
reviewed_by: ""
---

Hai thành phần của bức tranh vòng không có gì tương tự ở kiểu hữu hạn: một đại số Heisenberg nằm trong $\hat L$, và các môđun thu được khi cho $t$ nhận giá trị tại các điểm của $\mathbb{C}^\times$.

Giữ các ký hiệu của @sec:afla-loop, với $\hat L = L\dot{\mathfrak{g}} \oplus \mathbb{C}K$ và móc @eq:afla-hat-bracket.

## Đại số con Heisenberg thuần nhất

::: definition def:afla-heisenberg (Đại số con Heisenberg thuần nhất) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
**Đại số con Heisenberg thuần nhất** của $\hat L$ là $\mathfrak{s} = \bigoplus_{n \in \mathbb{Z}} t^n\dot{\mathfrak{h}} \oplus \mathbb{C}K$.
:::

Vì $\dot{\mathfrak{h}}$ abel, @eq:afla-hat-bracket cho
$$ [t^m h, t^n h'] = m\,\delta_{m, -n}(h \mid h')\,K \qquad (h, h' \in \dot{\mathfrak{h}}) . $$
Vậy $\mathfrak{s}$ là một đại số con, và $[\mathfrak{s}, \mathfrak{s}] = \mathbb{C}K$. Dạng không suy biến trên $\dot{\mathfrak{h}}$, và một dạng đối xứng không suy biến trên $\mathbb{C}$ có một cơ sở trực chuẩn $h^1, \dots, h^\ell$. Đặt $p_{m,a} = t^m h^a$ và $q_{m,a} = t^{-m}h^a / m$ với $m \ge 1$. Khi đó
$$ [p_{m,a}, q_{n,b}] = \delta_{mn}\delta_{ab}K, \qquad [p_{m,a}, p_{n,b}] = [q_{m,a}, q_{n,b}] = 0 . $$
Đây là các hệ thức của [[heisenberg-lie-algebra|đại số Heisenberg]] của @ex:afla-heisenberg, với vô hạn cặp và cùng một phần tử tâm. Các phần tử $t^0 h$ và $K$ giao hoán với mọi phần tử của $\mathfrak{s}$, và @exr:afla-heisenberg-centre chỉ ra rằng tâm của $\mathfrak{s}$ là bao tuyến tính của chúng. Tên gọi đến từ sự phân bậc theo $d$: $\mathfrak{s}$ là bao tuyến tính của các vectơ riêng của $\operatorname{ad} d$ có các trọng $n\delta$. Với $\mathfrak{sl}_2$, $\mathfrak{s}$ có cơ sở gồm $h_n = t^n h$ và $K$, với $[h_m, h_n] = 2m\,\delta_{m, -n}K$.

## Các môđun lấy giá trị

Với $a \in \mathbb{C}^\times$, ánh xạ $\operatorname{ev}_a \colon L\dot{\mathfrak{g}} \to \dot{\mathfrak{g}}$, $t^n x \mapsto a^n x$, thay $t$ bằng $a$. Nó là một đồng cấu, vì $a^{m+n}[x, y] = [a^m x, a^n y]$.

::: definition def:afla-evaluation (Môđun lấy giá trị) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Cho $V$ là một môđun trên $\dot{\mathfrak{g}}$ và $a \in \mathbb{C}^\times$. **Môđun lấy giá trị** $V(a)$ là không gian $V$ với $t^n x \cdot v = a^n\, x v$. Ta xem nó như một môđun trên $\hat L$ mà trên đó $K$ tác động bằng $0$.
:::

Đây là một môđun trên $\hat L$: nó là $V$ được kéo lùi dọc theo hợp của $\operatorname{ev}_a$ với ánh xạ thương $\hat L \to L\dot{\mathfrak{g}}$, ánh xạ gửi $K$ đến $0$. Với $N$ môđun $V_k(a_k)$, tích tensor $V_1(a_1) \otimes \dots \otimes V_N(a_N)$ cũng là một môđun trên $\hat L$: một phần tử $y$ tác động bằng $\sum_k 1 \otimes \dots \otimes y \otimes \dots \otimes 1$, với $y$ ở vị trí thứ $k$.

::: lemma lem:afla-tensor (Tích tensor của các môđun bất khả quy) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Cho $\mathfrak{a}$ và $\mathfrak{b}$ là các đại số Lie trên $\mathbb{C}$, cho $V$ là một môđun bất khả quy hữu hạn chiều trên $\mathfrak{a}$, và cho $W$ là một môđun bất khả quy trên $\mathfrak{b}$. Khi đó $V \otimes W$ là một môđun bất khả quy trên $\mathfrak{a} \oplus \mathfrak{b}$, với $(x, y)(v \otimes w) = xv \otimes w + v \otimes yw$.
:::

::: proof
Kế hoạch: một môđun con khác không $U$ chứa một tensor thuần, nhờ một tensor có độ dài nhỏ nhất và bổ đề Schur; một tensor thuần sinh ra $V \otimes W$.

Cho $R \subseteq \operatorname{End}(V)$ và $S \subseteq \operatorname{End}(W)$ là các đại số con kết hợp có đơn vị $1$ sinh bởi các toán tử của $\mathfrak{a}$ và của $\mathfrak{b}$. Một không gian con của $V$ là một môđun con trên $\mathfrak{a}$ khi và chỉ khi nó là một môđun con trên $R$, nên $V$ là một môđun đơn trên $R$ và $W$ là một môđun đơn trên $S$. Toán tử của $(x, 0)$ là $x \otimes 1$, nên $U$ ổn định dưới mọi $r \otimes 1$ với $r \in R$, và tương tự, ổn định dưới mọi $1 \otimes s$ với $s \in S$.

Chọn $0 \ne u = \sum_{k=1}^{m} v_k \otimes w_k$ trong $U$ với $m$ nhỏ nhất. Khi đó $v_1, \dots, v_m$ độc lập tuyến tính, và $w_1, \dots, w_m$ cũng vậy. Lấy $r \in R$ với $rv_1 = 0$. Khi đó $(r \otimes 1)u = \sum_{k \ge 2} rv_k \otimes w_k$ nằm trong $U$ và ngắn hơn, nên nó bằng $0$; vì các $w_k$ độc lập tuyến tính, $rv_k = 0$ với mọi $k$. Vậy với mỗi $k$, ánh xạ $\varphi_k(rv_1) = rv_k$ xác định tốt trên $Rv_1$. Bây giờ $Rv_1$ là một môđun con khác không của $V$, nên $Rv_1 = V$, và $\varphi_k$ là một ánh xạ $R$-tuyến tính $V \to V$. Theo @prop:ssm-schur-closed, $\varphi_k = c_k \cdot \mathrm{id}$, nên $v_k = \varphi_k(v_1) = c_k v_1$. Vì các $v_k$ độc lập tuyến tính, $m = 1$, và $u = v_1 \otimes w_1$ với $v_1, w_1 \ne 0$. Cuối cùng, $U$ chứa $(r \otimes 1)(1 \otimes s)u = rv_1 \otimes sw_1$ với mọi $r, s$, và $Rv_1 = V$, $Sw_1 = W$. Vậy $U = V \otimes W$.
:::

::: proposition prop:afla-evaluation (Các môđun lấy giá trị tại các điểm phân biệt) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Cho $a_1, \dots, a_N \in \mathbb{C}^\times$ đôi một khác nhau, và cho $V_1, \dots, V_N$ là các môđun bất khả quy hữu hạn chiều trên $\dot{\mathfrak{g}}$. Khi đó $V_1(a_1) \otimes \dots \otimes V_N(a_N)$ là một môđun bất khả quy trên $\hat L$ và trên $L\dot{\mathfrak{g}}$.
:::

::: proof
Ánh xạ $\operatorname{ev} \colon L\dot{\mathfrak{g}} \to \dot{\mathfrak{g}}^{\oplus N}$, $t^n x \mapsto (a_1^n x, \dots, a_N^n x)$, là một đồng cấu, vì mỗi thành phần là $\operatorname{ev}_{a_k}$. Nó là toàn ánh. Thật vậy, cho $p_k(t) = \prod_{j \ne k}(t - a_j)/(a_k - a_j)$; khi đó $p_k(a_j) = \delta_{jk}$, nên $p_k(t)x$ được gửi đến $x$ ở vị trí thứ $k$ và đến $0$ ở các vị trí khác. Môđun trong phát biểu là môđun $V_1 \otimes \dots \otimes V_N$ trên $\dot{\mathfrak{g}}^{\oplus N}$, được kéo lùi dọc theo $\operatorname{ev}$, với $K$ tác động bằng $0$. Vì $\operatorname{ev}$ là toàn ánh, một không gian con ổn định dưới $\hat L$ khi và chỉ khi nó ổn định dưới $\dot{\mathfrak{g}}^{\oplus N}$. Theo @lem:afla-tensor và quy nạp, môđun này bất khả quy.
:::

Các điểm phải phân biệt. Nếu $a_1 = a_2 = a$, thì $t^n x$ tác động lên $V_1(a) \otimes V_2(a)$ bằng $a^n(x \otimes 1 + 1 \otimes x)$. Vậy các môđun con là các môđun con trên $\dot{\mathfrak{g}}$ của $V_1 \otimes V_2$, và với $V_1 = V_2 = \mathbb{C}^2$ có đúng hai môđun con thực sự khác không, có số chiều $3$ và $1$ (@exr:afla-same-point).

::: example ex:afla-two-points (Môđun $\mathbb{C}^2(2) \otimes \mathbb{C}^2(3)$)
Cho $\dot{\mathfrak{g}} = \mathfrak{sl}_2$ và $V = \mathbb{C}^2$. Trên $V(2) \otimes V(3)$, các phần tử $e$ và $te$ tác động bằng $e \otimes 1 + 1 \otimes e$ và $2e \otimes 1 + 3(1 \otimes e)$. Vậy $3e - te$ tác động bằng $e \otimes 1$, và $te - 2e$ tác động bằng $1 \otimes e$. Tương tự, ta được $f \otimes 1$, $1 \otimes f$, $h \otimes 1$ và $1 \otimes h$: ở đây $p_1(t) = (t - 3)/(2 - 3) = 3 - t$. Các toán tử này sinh ra đại số của mọi ma trận $4 \times 4$, có số chiều $16$. Tại một điểm, $V(2) \otimes V(2)$, các toán tử cùng với $1$ sinh ra một đại số có số chiều $10 = 3^2 + 1^2$, là tổng ứng với hai khối có số chiều $3$ và $1$. Phép kiểm thử `TestEvaluation` tính cả hai số chiều này.
:::

Phần tử tâm tác động bằng $0$ trên mọi môđun này, và điều này là bắt buộc.

::: proposition prop:afla-k-zero (Tâm trên các môđun hữu hạn chiều) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
$K$ tác động bằng $0$ lên mọi môđun bất khả quy hữu hạn chiều trên $\hat L$. Vậy các môđun này chính là các môđun bất khả quy hữu hạn chiều trên $L\dot{\mathfrak{g}}$, với $K$ tác động bằng $0$.
:::

::: proof
Cho $V$ là một môđun như vậy. Vì $K$ là phần tử tâm, nó giao hoán với các toán tử của $\hat L$, nên theo @prop:ssm-schur-closed nó tác động bằng một vô hướng $c$. Theo @eq:afla-hat-bracket, $[t\theta^\vee, t^{-1}\theta^\vee] = (\theta^\vee \mid \theta^\vee)K = 2K$. Vậy $2c \cdot \mathrm{id}_V$ là giao hoán tử của hai toán tử trên $V$, và vết của nó bằng $0$. Vì $\dim V \ne 0$, ta có $c = 0$.
:::

Cùng lập luận về vết ấy cho thấy nhiều hơn: nếu $K$ tác động lên một môđun $V$ bằng một vô hướng $c \ne 0$, thì $V$ vô hạn chiều. Các môđun bất khả quy hữu hạn chiều trên $L\dot{\mathfrak{g}}$ đã được biết. Ta chỉ phát biểu kết quả này, không chứng minh.

::: theorem thm:afla-chari (Các môđun bất khả quy hữu hạn chiều) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Mọi môđun bất khả quy hữu hạn chiều trên $L\dot{\mathfrak{g}}$ đều đẳng cấu với một môđun $V(\lambda_1)(a_1) \otimes \dots \otimes V(\lambda_N)(a_N)$, trong đó các $\lambda_k$ là các trọng nguyên trội của $\dot{\mathfrak{g}}$, $V(\lambda_k)$ là môđun bất khả quy có trọng cao nhất $\lambda_k$, và $a_1, \dots, a_N \in \mathbb{C}^\times$ đôi một khác nhau. Ngược lại, mỗi môđun như vậy đều bất khả quy.
:::

Đây là định lý của [@chari2010, Section 4.1]. Chiều ngược lại là @prop:afla-evaluation. Chari viết rằng định lý suy ra từ hai kết quả trước đó, mà bà ghi công cho các bài báo năm 1986 của Chari và của Chari và Pressley. Bà nói thêm rằng Rao đã cho một chứng minh trực tiếp hơn vào năm 1993 [@chari2010].

::: check chk:afla-heisenberg

1. Trong $\widehat{\mathfrak{sl}}_2$, tính $[h_3, h_{-3}]$ và $[h_3, h_{-2}]$.
2. Trên $V(a) \otimes V(b)$ với $a \ne b$, phần tử nào của $L\mathfrak{sl}_2$ tác động bằng $f \otimes 1$?
:::
