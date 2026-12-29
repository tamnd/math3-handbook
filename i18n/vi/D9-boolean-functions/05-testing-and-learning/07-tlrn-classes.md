---
title: "Ba lớp hàm"
source: content/D9-boolean-functions/05-testing-and-learning/07-tlrn-classes.md
source_hash: "068736c1"
translator: agent
reviewed_by: ""
---

Thuật toán bậc thấp dùng được cho mọi lớp hàm mà các phần tử của nó tập trung ở các bậc thấp. @sec:tlrn-concentration đã nêu ba cách chứng minh sự tập trung: tổng độ ảnh hưởng nhỏ, độ nhạy với nhiễu nhỏ và cây quyết định nhỏ. Trong mục này, ta áp dụng hai cách đầu cho ba lớp hàm: các hàm tăng, các nửa không gian và các công thức ở dạng chuẩn tuyển. Ở cuối mục, ta phát biểu, không chứng minh, một kết quả về các mạch có độ sâu nhỏ.

Trong mỗi hệ quả, “học được” là theo @def:tlrn-learning, với thuật toán bậc thấp của @thm:tlrn-low-degree cho họ các tập có kích thước nhiều nhất là $d$, chạy với $\frac{\varepsilon}{2}$ thay cho $\varepsilon$. Vậy nó dùng

$$ m = \Big\lceil \frac{4N}{\varepsilon} \ln \frac{2N}{\eta} \Big\rceil $$

ví dụ và $O(mNn)$ bước, trong đó $N = \sum_{j \le d} \binom{n}{j} \le (n + 1)^d$.

## Các hàm tăng

::: corollary cor:tlrn-monotone (Các hàm tăng) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $n \ge 1$ và $0 < \varepsilon < 1$. Mọi hàm tăng $f \colon \{-1, 1\}^n \to \{-1, 1\}$ đều có $\mathbf{I}[f] \le \sqrt{n}$, và nó là $\varepsilon$-tập trung đến bậc $\sqrt{n}/\varepsilon$. Vậy các hàm tăng trên $n$ bit là học được với sai số $\varepsilon$ và xác suất thất bại $\eta$, với $d = \lfloor 2\sqrt{n}/\varepsilon \rfloor$, trong thời gian $n^{O(\sqrt{n}/\varepsilon)} \log(1/\eta)$.
:::

::: proof
Với một hàm tăng $f$, @prop:infl-monotone cho $\operatorname{Inf}_i[f] = \hat{f}(\{i\})$ với mỗi $i$. Vậy $\mathbf{I}[f] = \sum_i \hat{f}(\{i\})$. Phần 1 của @thm:infl-majority đúng với mọi $n \ge 1$ và cho $\sum_i \hat{f}(\{i\}) \le \mathbb{E}\lvert x_1 + \dots + x_n \rvert$. Áp dụng bất đẳng thức Jensen (@thm:jensen) cho hàm bình phương, ta được

$$ \mathbb{E}\lvert x_1 + \dots + x_n \rvert \le \sqrt{\mathbb{E}[(x_1 + \dots + x_n)^2]} = \sqrt{n} , $$

vì $\mathbb{E}[x_i x_j] = 0$ với $i \ne j$ và $x_i^2 = 1$. @prop:tlrn-influence cho sự tập trung. Với $\frac{\varepsilon}{2}$ thay cho $\varepsilon$, bậc là $2\sqrt{n}/\varepsilon$, và ta áp dụng được @thm:tlrn-low-degree. Khi đó $N \le (n + 1)^d$, và $m N n$ là $n^{O(\sqrt{n}/\varepsilon)} \log(1/\eta)$.
:::

Thời gian này không phải là đa thức, nhưng nó nhỏ hơn $2^n$ rất nhiều khi $\varepsilon$ cố định và $n$ lớn. Cận chỉ có ích khi $2\sqrt{n}/\varepsilon < n$, tức là $n > 4/\varepsilon^2$. Với $n = 100$ và $\varepsilon = 0.1$, nó cho $d = 200 > n$, và điều này không tốt hơn việc dùng cả $2^{100}$ tập. O'Donnell chứng minh kết quả này trong [@odonnell2014, Corollary 3.33] và ghi công cho Bshouty và Tamon [@bshoutytamon1996], [@odonnell2014, Section 3.6].

## Các nửa không gian

::: corollary cor:tlrn-halfspaces (Các nửa không gian) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $0 < \varepsilon < 1$. Mọi hàm ngưỡng tuyến tính $f$ (@def:nstb-halfspace) đều là $\varepsilon$-tập trung đến bậc $27/(2\varepsilon^2)$. Vậy các hàm ngưỡng tuyến tính trên $n$ bit là học được với sai số $\varepsilon$ và xác suất thất bại $\eta$, với $d = \lfloor 54/\varepsilon^2 \rfloor$, trong thời gian $n^{O(1/\varepsilon^2)} \log(1/\eta)$.
:::

::: proof
Đặt $\delta = 2\varepsilon^2/27$, nên $0 < \delta \le \frac{2}{27} < \frac{1}{2}$. Định lý Peres (@thm:nstb-peres) cho $\operatorname{NS}_\delta[f] \le \sqrt{3\delta/2} = \frac{\varepsilon}{3}$. Theo @prop:tlrn-noise, $f$ là $\varepsilon'$-tập trung đến bậc $1/\delta = 27/(2\varepsilon^2)$, với

$$ \varepsilon' = \frac{2}{1 - e^{-2}} \cdot \frac{\varepsilon}{3} \le 2.32 \cdot \frac{\varepsilon}{3} < \varepsilon . $$

Để học, thay $\varepsilon$ bằng $\frac{\varepsilon}{2}$: bậc trở thành $27 \cdot 4/(2\varepsilon^2) = 54/\varepsilon^2$, và ta áp dụng được @thm:tlrn-low-degree.
:::

Với $\varepsilon = 0.1$, hệ quả dùng $\delta = 0.000741$ và cho sự tập trung đến bậc $1350$. Ở đây các số cũng lớn, nhưng số mũ của $n$ không phụ thuộc vào $n$. Cách tiếp cận qua độ nhạy với nhiễu là của Klivans, O'Donnell và Servedio [@klivansodonnellservedio2004], như O'Donnell ghi lại [@odonnell2014, Section 3.6]. Cùng chứng minh đó dùng được cho một hàm của vài nửa không gian, vì độ nhạy với nhiễu của nó nhiều nhất là tổng các độ nhạy với nhiễu của chúng (@exr:tlrn-halfspaces).

## Các công thức ở dạng chuẩn tuyển

Như trong @def:infl-tribes, giá trị $-1$ nghĩa là “đúng” và $1$ nghĩa là “sai”. Một *literal* là $x_i$, nhận giá trị “đúng” khi $x_i = -1$, hoặc phủ định $\neg x_i$ của nó, nhận giá trị “đúng” khi $x_i = 1$.

::: definition def:tlrn-dnf (Công thức DNF, độ rộng và kích thước) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Một *số hạng* là một AND của các literal trên các tọa độ phân biệt; nó “đúng” khi mọi literal của nó đều “đúng”. Một *công thức DNF* là một OR của các số hạng; nó “đúng” khi có ít nhất một số hạng “đúng”. Số literal lớn nhất trong một số hạng là **độ rộng của công thức DNF**, và số các số hạng là *kích thước* của công thức. Công thức không có số hạng nào luôn “sai”, và độ rộng của nó là $0$. Một hàm $f \colon \{-1, 1\}^n \to \{-1, 1\}$ có một DNF độ rộng $w$ nếu có một công thức DNF có độ rộng nhiều nhất là $w$ tính nó.
:::

Hàm $\mathrm{Tribes}_{w, s}$ là một DNF có độ rộng $w$ và kích thước $s$. Mọi $f$ đều có một DNF độ rộng $n$, với một số hạng cho mỗi điểm mà tại đó $f$ “đúng”.

::: proposition prop:tlrn-dnf-influence (Tổng độ ảnh hưởng của một DNF) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Nếu $f$ có một DNF độ rộng $w$, thì $\mathbf{I}[f] \le 2w \Pr[f = -1] \le 2w$. Vậy $f$ là $\varepsilon$-tập trung đến bậc $2w/\varepsilon$ với mỗi $\varepsilon > 0$.
:::

::: proof
Cho $\operatorname{piv}(x)$ là số tọa độ then chốt của $f$ tại $x$ (@def:infl-influence). Theo định nghĩa của độ ảnh hưởng, $\mathbf{I}[f] = \sum_i \Pr_x[f(x) \ne f(x^{\oplus i})] = \mathbb{E}[\operatorname{piv}(x)]$. Gọi một cặp $\{x, x^{\oplus i}\}$ có $f(x) \ne f(x^{\oplus i})$ là một cạnh nhạy. Tổng $\sum_x \operatorname{piv}(x)$ đếm mỗi cạnh nhạy hai lần, một lần ở mỗi đầu. Đúng một đầu của một cạnh nhạy là một điểm mà tại đó $f$ “đúng”. Vậy tổng trên các điểm “đúng” đếm mỗi cạnh nhạy một lần, và

$$ \mathbf{I}[f] = \mathbb{E}[\operatorname{piv}(x)] = 2 \, \mathbb{E}\big[ \mathbf{1}[f(x) = -1] \operatorname{piv}(x) \big] . $$

Bây giờ cho $f(x) = -1$, và lấy một số hạng $T$ “đúng” tại $x$. Nếu $i$ là một tọa độ then chốt tại $x$, thì $f(x^{\oplus i})$ “sai”, nên $T$ “sai” tại $x^{\oplus i}$. Khi đó việc đổi $x_i$ làm đổi một literal của $T$, nên $T$ chứa $x_i$ hoặc $\neg x_i$. Vậy $\operatorname{piv}(x) \le w$ tại mỗi điểm “đúng”, và $\mathbf{I}[f] \le 2w \Pr[f = -1]$. @prop:tlrn-influence cho sự tập trung.
:::

Chứng minh không chặn số tọa độ then chốt tại một điểm “sai”. Ở đó, một tọa độ then chốt có thể nằm trong bất kỳ số hạng nào có đúng một literal “sai”. Với $\mathrm{Tribes}_{2,2}$, mỗi tọa độ có độ ảnh hưởng $\frac{3}{8}$, nên $\mathbf{I}[f] = \frac{3}{2}$, và $\Pr[f = -1] = \frac{7}{16}$. Cận là $2 \cdot 2 \cdot \frac{7}{16} = \frac{7}{4}$. @fig:tlrn-dnf minh họa bước “một tọa độ then chốt nằm trong một số hạng ‘đúng’”.

::: figure fig:tlrn-dnf {fig=d9-tlrn-dnf width=0.75}
DNF $(x_1 \wedge x_2 \wedge x_3) \vee (\neg x_1 \wedge x_2 \wedge x_4) \vee (x_4 \wedge x_5 \wedge \neg x_6)$ tại điểm mà ở đó $x_5$ “sai” và mọi $x_i$ khác đều “đúng”. Số hạng thứ nhất “đúng”, nên công thức “đúng”. Lật $x_2$ hoặc $x_3$ làm công thức thành “sai”, nên hai tọa độ này là tọa độ then chốt. Lật $x_1$ làm số hạng thứ hai thành “đúng”, nên $x_1$ không phải là tọa độ then chốt, dù nó nằm trong số hạng “đúng”.
:::

Một DNF có kích thước $s$ có thể có các số hạng rộng. Nhưng một số hạng có độ rộng lớn hơn $\log_2(s/\varepsilon)$ “đúng” với xác suất nhỏ hơn $\frac{\varepsilon}{s}$. Vậy ta có thể bỏ mọi số hạng như vậy và chỉ làm đổi $f$ tại không quá một tỉ lệ $\varepsilon$ số điểm. Sau đó, mệnh đề áp dụng được cho công thức hẹp (@exr:tlrn-dnf-size). Điều này cho sự tập trung đến bậc $O(\log(2s/\varepsilon)/\varepsilon)$, và cho việc học các DNF có kích thước $s$ trong thời gian $n^{O(\log(2s/\varepsilon)/\varepsilon)} \log(1/\eta)$.

## Các mạch có độ sâu nhỏ

Một DNF là một OR của các AND. Một *mạch có độ sâu $d$* có $d$ tầng cổng AND và OR xen kẽ nhau, với số đầu vào của mỗi cổng không bị chặn, đặt trên một tầng các literal. *Kích thước* của mạch là số cổng nằm dưới cổng ra. Ta phát biểu kết quả chính của Linial, Mansour và Nisan [@linialmansournisan1993] theo dạng của O'Donnell [@odonnell2014, Section 4.5]. Ta không chứng minh kết quả này ở đây; chứng minh của nó dùng bổ đề chuyển đổi của Håstad.

::: theorem thm:tlrn-lmn (Linial, Mansour và Nisan) {lean="none: stated only; Mathlib has no Boolean circuits"}
Có một hằng số $C$ với tính chất sau. Cho $d \ge 2$, và cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ được tính bởi một mạch có độ sâu $d$ và kích thước $s > 1$. Cho $0 < \varepsilon \le \frac{1}{2}$. Khi đó $f$ là $\varepsilon$-tập trung đến bậc $(C \log(s/\varepsilon))^{d-1} \log(1/\varepsilon)$.
:::

Đây là một hệ quả. Cho $0 < \varepsilon_0 \le \frac{1}{2}$, và cho $f$ trùng với hàm chẵn lẻ $\chi_{[n]}$ trên một tỉ lệ $\frac{1}{2} + \varepsilon_0$ số điểm. Theo @prop:tlrn-distance, $\hat{f}([n]) = 1 - 2(\frac{1}{2} - \varepsilon_0) = 2\varepsilon_0$, nên trọng lượng ở bậc $n$ là $4\varepsilon_0^2$. Lấy $\varepsilon = 2\varepsilon_0^2 \le \frac{1}{2}$. Nếu bậc $D$ của định lý nhỏ hơn $n$, thì trọng lượng ở các bậc lớn hơn $D$ sẽ ít nhất là $4\varepsilon_0^2 > \varepsilon$, và điều này mâu thuẫn với định lý. Vậy

$$ n \le \Big( C \log \frac{s}{2\varepsilon_0^2} \Big)^{d-1} \log \frac{1}{2\varepsilon_0^2} . $$

Vậy với $d$ và $\varepsilon_0$ cố định, có một $c > 0$ sao cho $s \ge 2^{c \, n^{1/(d-1)}}$ với mọi $n$ lớn. O'Donnell cũng suy ra một cận $\mathbf{I}[f] \le O(\log s)^{d-1}$ với $s \ge 2$, và việc học các mạch như vậy có kích thước đa thức theo $n$ trong thời gian $n^{O(\log^d n)}$ [@odonnell2014, Section 4.5]. Ta cũng không chứng minh các kết quả này.

::: check chk:tlrn-classes

1. Hãy nêu một cận cho $\mathbf{I}[f]$ với một hàm tăng $f$ trên $49$ bit.
2. Một DNF có độ rộng $3$ và “đúng” tại $\frac{1}{4}$ số điểm. Hãy chặn tổng độ ảnh hưởng của nó.
3. Trong @fig:tlrn-dnf, $x_4$ có phải là một tọa độ then chốt không?
:::
