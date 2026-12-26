---
title: "Các biến tác dụng-góc"
source: content/C8-classical-mechanics/10-liouville-arnold/07-larn-angles.md
source_hash: "a60df4b2"
translator: agent
reviewed_by: ""
---

Ta có các góc trên mỗi xuyến và các tác dụng cắt ngang các xuyến. Ta dời các góc trên mỗi xuyến sao cho cả hai cùng nhau trở thành các tọa độ chính tắc [@arnold1989, §50].

## Định lý

::: theorem thm:larn-action-angle (Biến tác dụng-góc) {lean="none: chứng minh cần một họ trơn các xuyến bất biến và các dạng đóng trên đó, mà Mathlib không có"}
Cho $F_1, \dots, F_n$ là các tích phân đầu giao hoán Poisson của $H$ trên $(N, \omega)$, và cho $\mathcal{T}$ là một thành phần chính quy compact của $M_{f^0}$. Có một tập mở $W \supseteq \mathcal{T}$, một tập mở $D \subseteq \mathbb{R}^n$ và một vi phôi $(\varphi, I) \colon W \to T^n \times D$ sao cho
$$ \omega = \sum_{j = 1}^nd\varphi_j \wedge dI_j , $$ {#eq:larn-canonical}
$I$ là một hàm của $F$, và $H$ là một hàm $E(I)$ của $I$. Nếu $\omega = -d\lambda$ trên $N$, ta có thể lấy $I_j$ là các tác dụng @eq:larn-action-integral. Trong các tọa độ này các phương trình Hamilton là
$$ I_j' = 0 , \qquad \varphi_j' = \nu_j(I) = \frac{\partial E}{\partial I_j}(I) , $$ {#eq:larn-equations}
với các nghiệm $I = \text{const}$, $\varphi(t) = \varphi(0) + t\nu(I)$.
:::

::: proof
Cho $\Psi \colon T^n \times B \to W$ là họ của @lem:larn-neighbor-tori, với các góc mà ta viết là $\tilde\varphi$.

*Một nguyên hàm gần xuyến.* Dạng $\Psi^*\omega$ đóng, và nó bằng không trên $T^n \times \{f^0\}$ theo @prop:larn-lagrangian. Ánh xạ đồng nhất của $T^n \times B$ đồng luân với ánh xạ $(\tilde\varphi, f) \mapsto (\tilde\varphi, f^0)$, vì $B$ là một hình cầu. Theo @thm:drc-homotopy-invariance lớp của $\Psi^*\omega$ là lớp của kéo lùi của nó qua ánh xạ này, và lớp đó là $0$. Vậy $\omega = -d\lambda$ trên $W$ với một $\lambda$ nào đó. Trên $T^*Q$ ta lấy $\lambda = \sum p_i\,dq^i$.

*Các tọa độ $(\tilde\varphi, I)$.* Theo @lem:larn-actions-independent ánh xạ $f \mapsto I(f)$ là một vi phôi địa phương. Sau khi ta thu nhỏ $B$, nó là một vi phôi lên một tập mở $D$, và ta có thể chọn $B$ sao cho $D$ là một hình cầu. Vậy $(\tilde\varphi, I)$ là các tọa độ trên $W$. Theo cùng bổ đề đó trường $\partial_{\tilde\varphi_j}$ trong các tọa độ này là trường Hamilton của $I_j$. Vậy $\omega(\partial_{\tilde\varphi_j}, w) = dI_j(w)$ với mọi $w$, và
$$ \omega = \sum_jd\tilde\varphi_j \wedge dI_j + \beta , \qquad \beta = \sum_{i < j}\beta_{ij}\,dI_i \wedge dI_j . $$ {#eq:larn-before-shift}

*Phép dời.* Vì $d\omega = 0$, ta có $d\beta = 0$. Phần của $d\beta$ chứa $d\tilde\varphi_k \wedge dI_i \wedge dI_j$ là $\partial\beta_{ij}/\partial\tilde\varphi_k$. Vậy $\beta$ chỉ phụ thuộc $I$, và nó là một dạng đóng trên hình cầu $D$. Theo @thm:drc-poincare-lemma, $\beta = d\alpha$ với $\alpha = \sum_js_j(I)\,dI_j$. Đặt $\varphi_j = \tilde\varphi_j + s_j(I)$. Khi đó
$$ \sum_jd\varphi_j \wedge dI_j = \sum_jd\tilde\varphi_j \wedge dI_j + d\alpha = \omega . $$
Trên mỗi xuyến các góc chỉ bị dời đi các hằng số, nên $(\varphi, I)$ vẫn là một vi phôi lên $T^n \times D$.

*Các phương trình.* $H$ không đổi trên mỗi xuyến: $dH = \omega(X_H, \cdot)$ bằng không trên các vectơ tiếp xúc của xuyến theo khẳng định 4 của @prop:larn-commuting và @prop:larn-lagrangian. Vậy $H = E(I)$, và @eq:larn-equations là các phương trình Hamilton trong các tọa độ chính tắc, với $\varphi$ là vị trí và $I$ là động lượng.
:::

::: definition def:larn-action-angle (Biến tác dụng-góc) {lean="none: math3-lean có định nghĩa này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Các tọa độ $(\varphi, I)$ như trong @thm:larn-action-angle, với các góc $\varphi_j$ modulo $2\pi$, là các **biến tác dụng-góc** gần $\mathcal{T}$. Các $I_j$ là các **biến tác dụng** và các $\varphi_j$ là các **biến góc**.
:::

Các góc mới trùng với các góc của @thm:larn-liouville-arnold trên mỗi xuyến, sai khác một hằng số. Vậy các tần số trong @eq:larn-equations là các tần số cũ, bây giờ là các hàm của $I$. Hai chuyển động trên các xuyến lân cận có khoảng cách tăng nhiều nhất tuyến tính theo $t$, vì $\varphi(t) = \varphi(0) + t\nu(I)$. Sự tăng theo hàm mũ, như trong @fig:lagm-chaos, không xảy ra bên trong $W$.

Chúng duy nhất đến mức nào? Cho $(\varphi', I')$ là các biến tác dụng-góc khác trên $W$ có cùng các xuyến $I' = \text{const}$. Khi đó $I'$ là một hàm của $I$, và dòng của $I'_j$ dời $\varphi$ một lượng $s\,\partial I'_j/\partial I_k$. Tại $s = 2\pi$ nó là ánh xạ đồng nhất, nên mọi $\partial I'_j/\partial I_k$ đều là số nguyên. Do tính liên tục chúng là hằng số nếu $D$ liên thông. Vậy $I' = CI + \text{const}$ với một ma trận nguyên $C$. Do tính đối xứng $C^{-1}$ cũng là một ma trận nguyên, và $C \in \mathrm{GL}_n(\mathbb{Z})$.

::: example ex:larn-oscillator-variables (Dao động tử)
Cho $n = 1$ và $H = \frac12(p^2 + \nu^2q^2)$ với $\nu > 0$. Mức $H = E$ là một elip với các bán trục $\sqrt{2E}/\nu$ và $\sqrt{2E}$. Diện tích của nó là $2\pi E/\nu$, nên
$$ I = \frac E\nu , \qquad E(I) = \nu I , \qquad q = \sqrt{\frac{2I}\nu}\sin\varphi , \quad p = \sqrt{2I\nu}\cos\varphi . $$ {#eq:larn-oscillator}
Theo @ex:cano-polar và ánh xạ chính tắc $(q, p) \mapsto (q/\sqrt\nu, \sqrt\nu\,p)$ ta có $dq \wedge dp = d\varphi \wedge dI$. Tần số $dE/dI = \nu$ không phụ thuộc $I$. Hàm $I$ trơn tại gốc tọa độ, nhưng $\varphi$ không xác định ở đó. Gốc tọa độ không phải là một điểm chính quy.
:::

## Một hàm sinh

Các sách cổ điển tìm các góc từ một hàm $S$. Đây là phương pháp của Chương 9 (@def:hjac-generating-function và @prop:hjac-separation).

::: proposition prop:larn-generating (Các góc từ $S$) {lean="none: math3-lean chứng minh điều này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Cho $N = T^*Q$, và cho $x \in W$ là một điểm mà gần nó $(q, I) = (q^1, \dots, q^n, I_1, \dots, I_n)$ là các tọa độ của $N$. Gần $x$ có một hàm trơn $S(q, I)$ với
$$ p_i = \frac{\partial S}{\partial q^i} , \qquad \varphi_j = \frac{\partial S}{\partial I_j} . $$ {#eq:larn-generating}
Với $I$ cố định, các hiệu của $S$ là các tích phân $\int p\,dq$ dọc theo các đường cong trên xuyến.
:::

::: proof
Gần $x$ các góc có các giá trị trơn trong $\mathbb{R}$. Theo @eq:larn-canonical, $d\bigl( \sum p_i\,dq^i + \sum\varphi_j\,dI_j \bigr) = -\omega + \omega = 0$. Vậy dạng này là $dS$ gần $x$. Ta đọc ra các đạo hàm riêng trong các tọa độ $(q, I)$. Với $dI = 0$ ta được $dS = \sum p_i\,dq^i$.
:::

Dọc theo cả đường cong $\gamma_j$ hàm $S$ tăng $2\pi I_j$, theo @eq:larn-action-integral. Vậy $S$ có nhiều giá trị trên xuyến. Các đạo hàm $\varphi_j$ của nó tăng $2\pi$, đúng như phải thế.

::: pitfall pit:larn-folds (Các vị trí không phải là các tọa độ trên toàn xuyến)
Một xuyến có các nếp gấp trên $Q$: các điểm mà tại đó phép chiếu xuống $Q$ không phải là một vi phôi địa phương. Với $n = 1$ chúng là các điểm quay lại. Ở đó $q$ không phải là một tọa độ trên xuyến. Hàm $S(q)$ có hai nhánh gặp nhau ở đó, và $\partial^2S/\partial q^2$ không bị chặn. Vậy một chứng minh của @thm:larn-action-angle chỉ dùng $S$ có một lỗ hổng tại các nếp gấp. Chứng minh ở trên không dùng $q$.
:::

## Chu kỳ của một bậc tự do

::: corollary cor:larn-period (Chu kỳ và tác dụng) {lean="none: math3-lean chứng minh điều này cho không gian pha là một tập mở của một không gian vectơ, chưa cho mọi đa tạp symplectic"}
Cho $n = 1$, và giả sử thành phần chính quy của $H = E$ là một đường cong kín với mỗi $E$ trong một khoảng mở, tạo thành một họ trơn. Cho $I(E)$ là tác dụng của nó, với $\gamma$ được định hướng theo chuyển động. Khi đó chu kỳ là
$$ T(E) = 2\pi\,\frac{dI}{dE}(E) . $$ {#eq:larn-period}
:::

Bạn chứng minh điều này trong @exr:larn-period. Nói riêng, ở đây $dI/dE > 0$, nên $E(I)$ có đạo hàm $\nu = 2\pi/T \ne 0$. Với dao động tử $I = E/\nu$ cho $T = 2\pi/\nu$. Với các đường cong quanh một cực tiểu của $H$, hệ thức này cũng đúng cho diện tích: $T$ là tốc độ tăng của diện tích được bao theo năng lượng.

@fig:larn-action-angle cho thấy các biến tác dụng-góc của con lắc. Các đường có $\varphi$ không đổi chia mỗi chu kỳ thành các khoảng thời gian bằng nhau.

::: figure fig:larn-action-angle {fig=c8-larn-action-angle width=0.95}
Con lắc bên trong đường phân lưu của nó. (a) Năm mức với các bước $I$ bằng nhau, và mười hai đường cong $\varphi = \text{const}$. Mọi ô của một vành có cùng diện tích. (b) Các đường cong đó trong mặt phẳng của $\varphi$ và $I$. Chuyển động đi theo các đường nằm ngang, chậm hơn với $I$ lớn hơn. Đường nét đứt là đường phân lưu, $I = 8/\pi$.
:::

## Tác dụng trên máy tính

Với $H = p^2/(2m) + U(q)$ có các điểm quay lại $a < b$, tác dụng là $\frac1\pi\int_a^b\sqrt{2m(E - U)}\,dq$. Hàm dưới dấu tích phân có độ dốc vô hạn tại hai đầu. Phép đổi biến trong bước 3 loại bỏ điều này.

::: algorithm alg:larn-action (Tác dụng của một đường mức)
1. đầu vào: $m > 0$, $U$, $E$, các điểm quay lại $a < b$ với $U(a) = U(b) = E$, $U < E$ ở giữa chúng, $U'(a) \ne 0$, $U'(b) \ne 0$, và một số $n \ge 1$ các điểm nút
2. đặt $J = 0$
3. với $j = 0, \dots, n - 1$: đặt $s = (j + \frac12)\pi/n$ và $q = \frac{a + b}2 - \frac{b - a}2\cos s$
4. trong cùng bước đó tính $p = \sqrt{2m\max(0, E - U(q))}$, và cộng $p\,\frac{b - a}2\sin s$ vào $J$
5. trả về $J/n$
:::

```go file=examples/C8/actionangle/actionangle.go region=action
c, d := (a+b)/2, (b-a)/2
sum := 0.0
for j := 0; j < n; j++ {
    s := (float64(j) + 0.5) * math.Pi / float64(n)
    q := c - d*math.Cos(s)
    p := math.Sqrt(math.Max(0, 2*m*(e-u(q))))
    sum += p * d * math.Sin(s)
}
return sum / float64(n)
```

Hàm dưới dấu tích phân theo $s$ thác triển thành một hàm trơn có chu kỳ $2\pi$. Đây là lý do quy tắc điểm giữa tốt như vậy ở đây. Phép lấy cực đại với $0$ bảo vệ khỏi một số âm do sai số làm tròn trong $a$ và $b$. Nếu $U'(a) = 0$, như trên một đường phân lưu, điểm quay lại không đạt được trong thời gian hữu hạn. Tích phân vẫn tồn tại, nhưng quy tắc hội tụ chậm hơn.

::: algorithm alg:larn-frequency (Chu kỳ từ tác dụng)
1. đầu vào: một hàm $E \mapsto I(E)$ cho một họ các đường cong kín, một năng lượng $E$, và một bước $h > 0$ sao cho $E - h$ và $E + h$ thuộc họ này
2. tính $I_+ = I(E + h)$ và $I_- = I(E - h)$
3. trả về $T = 2\pi(I_+ - I_-)/(2h)$
:::

```go file=examples/C8/actionangle/actionangle.go region=frequency
return 2 * math.Pi * (action(e+h) - action(e-h)) / (2 * h)
```

Sai số vào khoảng $\frac{2\pi}6h^2I'''(E)$, cộng với các sai số làm tròn cỡ $10^{-16}/h$. Để có chu kỳ, ta không cần chuyển động nào và không cần đồng hồ, chỉ cần hai diện tích. Gần một đường phân lưu $I'''$ lớn, và $h$ phải nhỏ so với khoảng cách đến đường đó.

::: check chk:larn-angles
1. Cho $n = 1$ và $E(I) = I + I^2$ với $I > 0$. Tìm chu kỳ như một hàm của $E$.
2. Với $E(I) = \nu_1I_1 + \nu_2I_2$ dùng các góc mới $\varphi' = (\varphi_1 + \varphi_2, \varphi_2)$. Tìm $I'$ và $E(I')$.
3. Một hạt có khối lượng $m$ chuyển động tự do giữa hai bức tường cách nhau $\ell$. Tìm $I(E)$ từ diện tích, và kiểm tra @eq:larn-period.
:::
