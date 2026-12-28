---
title: "Những đa thức nào xuất hiện"
source: content/G14-cohomology-of-schemes/09-hilbert-polynomials/06-hpol-bounds.md
source_hash: "81370a16"
translator: agent
reviewed_by: ""
---

## Giống của một đường cong bậc d

Cho $X \subset \mathbb{P}^n$ là một đường cong có đa thức $dm + 1 - p_a$. Những cặp $(d, p_a)$ nào xuất hiện? Các đường cong phẳng có $p_a = \frac{(d-1)(d-2)}{2}$. Một phép chiếu xuống một mặt phẳng cho thấy đây là giá trị lớn nhất.

::: lemma lem:hpol-projection (Phép chiếu của một đường cong) {lean="none: thư viện này chưa phát biểu các phép chiếu của không gian xạ ảnh"}
Cho $k$ là một trường đóng đại số, $n \geq 3$, và $X \subset \mathbb{P}^n_k$ là một lược đồ con đóng nguyên có số chiều $1$ và bậc $d$. Khi đó có một điểm đóng $Q \notin X$ sao cho phép chiếu từ $Q$ là một cấu xạ hữu hạn $\pi : X \to \mathbb{P}^{n-1}_k$ với các tính chất sau. Ảnh $X'$ là một đường cong nguyên bậc $d$, và bó $\pi_\ast\mathcal{O}_X/\mathcal{O}_{X'}$ có độ dài hữu hạn $c$, với
$$ p_a(X') = p_a(X) + c . $$ {#eq:hpol-projection}
Ta có $c = 0$ khi và chỉ khi $\pi : X \to X'$ là một đẳng cấu.
:::

::: proof
*Tâm.* Gọi $K$ là trường hàm của $X$. Theo @prop:smo-fields, $\Omega_{K/k}$ có số chiều $1$, nên $X$ trơn tại điểm tổng quát của nó (@thm:smo-regular). Các điểm trơn lập thành một tập mở, nên có một điểm đóng $x \in X$ mà tại đó $X$ trơn. Gọi $T$ là tiếp tuyến của $X$ tại $x$. Phép chiếu từ $x$ đưa $X \setminus x$ vào $\mathbb{P}^{n-1}$, và bao đóng $Y$ của ảnh có số chiều nhiều nhất là $1$. Các phương trình của $Y$ xác định trong $\mathbb{P}^n$ một nón $Z$ có số chiều nhiều nhất là $2$, và $Z$ chứa mỗi đường thẳng nối $x$ với một điểm khác của $X$. Nói riêng, $X \subseteq Z$. Vì $n \geq 3$, có một điểm đóng $Q$ nằm ngoài $Z \cup T$.

*Cấu xạ.* Ta chọn các tọa độ với $Q = (0 : \dots : 0 : 1)$. Khi đó $\pi = (x_0 : \dots : x_{n-1})$ là một cấu xạ trên $X$ với $\pi^\ast\mathcal{O}(1) = \mathcal{O}_X(1)$. Với $i < n$, nghịch ảnh của tập $x_i \neq 0$ là lược đồ con đóng $X \cap \{x_i \neq 0\}$ của một không gian afin, nên nghịch ảnh này là afin. Bó $\pi_\ast\mathcal{O}_X$ mạch lạc, vì $\pi$ riêng (@thm:sfin-proper). Vậy $\pi$ hữu hạn.

*Thớ tại $\pi(x)$.* Xét như một tập hợp, thớ này là $\{x\}$: một điểm thứ hai $y$ sẽ nằm trên đường thẳng $Qx$, và khi đó $Q$ sẽ nằm trên đường thẳng nối $x$ và $y$. Thớ là một lược đồ con đóng của đường thẳng $Qx$ và của $X$. Không gian tiếp xúc của thớ tại $x$ bằng $0$, vì đường thẳng này không phải là $T$. Vậy vành địa phương của thớ có iđêan tối đại $0$, và thớ là một điểm rút gọn. Do đó $\pi_\ast\mathcal{O}_X \otimes \kappa(\pi(x)) = k$. Theo bổ đề Nakayama, $\mathcal{O}_{\mathbb{P}^{n-1}} \to \pi_\ast\mathcal{O}_X$ là toàn ánh ở gần $\pi(x)$.

*Phép đếm.* Gọi $X'$ là lược đồ con đóng có bó cấu trúc là ảnh của ánh xạ này. Lược đồ $X'$ là nguyên và có số chiều $1$, và ta có một dãy khớp
$$ 0 \to \mathcal{O}_{X'} \to \pi_\ast\mathcal{O}_X \to \mathcal{C} \to 0 . $$
Giá của $\mathcal{C}$ là một tập con đóng của $X'$ không chứa $\pi(x)$. Vậy giá này hữu hạn, và $\mathcal{C}$ có một độ dài hữu hạn $c$. Ta xoắn với $\mathcal{O}(m)$. Theo công thức chiếu (@prop:cech-projection) và @cor:shfc-leray, ta được
$$ P_X(m) = \chi(\pi_\ast\mathcal{O}_X(m)) = P_{X'}(m) + c . $$
So sánh các hệ số cho ta $\deg X' = d$ và $p_a(X') = p_a(X) + c$. Nếu $c = 0$ thì $\pi_\ast\mathcal{O}_X = \mathcal{O}_{X'}$, và cấu xạ hữu hạn $X \to X'$ là một đẳng cấu. Đảo lại, một đẳng cấu cho ta $c = 0$.
:::

::: theorem thm:hpol-genus-bound (Cận của giống) {lean="none: thư viện này chưa phát biểu các phép chiếu của không gian xạ ảnh"}
Cho $X$ là một lược đồ con đóng nguyên của $\mathbb{P}^n_k$ có số chiều $1$ và bậc $d$ trên một trường đóng đại số $k$. Khi đó
$$ p_a(X) \leq \frac{(d-1)(d-2)}{2} , $$ {#eq:hpol-genus-bound}
và có đẳng thức nếu $X$ nằm trong một mặt phẳng.
:::

::: proof
Với $n = 1$, ta có $X = \mathbb{P}^1$ và $0 = 0$. Với $n = 2$, đường cong được cho bởi một dạng, có bậc $d$ (@ex:hpol-list), và đẳng thức xảy ra (@ex:sfin-plane-curves). Một mặt phẳng tuyến tính trong $\mathbb{P}^n$ cho ta cùng các số đó. Với $n \geq 3$, ta áp dụng bổ đề $n - 2$ lần. Bậc vẫn là $d$, giống số học không nhỏ đi, và cuối cùng đường cong nằm trong $\mathbb{P}^2$.
:::

Vậy số $\frac{(d-1)(d-2)}{2} - p_a(X)$ là tổng độ dài mà các phép chiếu thêm vào tại các điểm kỳ dị của các ảnh. Với $d \geq 2$, đẳng thức chỉ xảy ra đối với các đường cong phẳng (@exr:hpol-genus-equality). Đường bậc ba xoắn được đưa đến một đường bậc ba phẳng với $c = 1$, có một điểm lùi hoặc một điểm nút. Đường cong hữu tỉ bậc bốn của @ex:hpol-quartic được đưa đến một đường cong phẳng bậc bốn với $c = 3$ (@fig:hpol-projection).

::: figure fig:hpol-projection {fig=g14-hpol-projection width=0.95}
Đường cong hữu tỉ bậc bốn gồm các điểm $(1 : t : t^3 : t^4)$, được chiếu từ $Q = (3 : 3 : 4 : -5)$. Ta vẽ mảnh $2x - 3y + 2z + w = 1$, trong đó $Q$ là một điểm ở vô cực và phép chiếu là phép chiếu song song. Trái: đường cong trong không gian và bóng của nó. Phải: ảnh trong mặt phẳng. Ảnh này có ba điểm kép, nên $p_a = 0 + 3$.
:::

## Các đa thức của mọi lược đồ con

Ta có thể nói gì về các lược đồ không nguyên? Các đa thức Hilbert của các lược đồ con đóng có một mô tả đầy đủ. Mô tả này bắt nguồn từ Macaulay [@macaulay1927].

::: theorem thm:hpol-macaulay (Macaulay) {lean="none: một kết quả được phát biểu, không được chứng minh trong tập này"}
Cho $k$ là một trường và $P \in \mathbb{Q}[z]$ là một đa thức khác không. Khi đó có một lược đồ con đóng $X \subseteq \mathbb{P}^n_k$ với một $n$ nào đó sao cho $P_X = P$ khi và chỉ khi có các số nguyên $b_1 \geq b_2 \geq \dots \geq b_r \geq 0$ với $r \geq 1$ và
$$ P(z) = \sum_{j=1}^{r} \binom{z + b_j - j + 1}{b_j} . $$ {#eq:hpol-macaulay}
Các số $r$ và $b_1, \dots, b_r$ được xác định bởi $P$.
:::

Ta không chứng minh định lý này. Phát biểu ở dạng này là Mệnh đề 2.3 của Staal [@staal2020], trong đó Staal nêu Macaulay và Gotzmann là nguồn.

Số hạng với $j = 1$ là đa thức của một không gian tuyến tính $\mathbb{P}^{b_1}$. Các số hạng khác có nghĩa gì? Chẳng hạn, $d$ số hạng với $b = 1$ cho ta
$$ \sum_{j=1}^{d} (z + 2 - j) = dz + 1 - \frac{(d-1)(d-2)}{2} . $$ {#eq:hpol-plane-terms}
Đây là đa thức của một đường cong phẳng bậc $d$, chẳng hạn của $d$ đường thẳng trong một mặt phẳng. Mỗi số hạng với $b = 0$ thêm vào một điểm. Vậy đối với các lược đồ có số chiều $1$, đa thức $dz + 1 - p_a$ có
$$ r = d + \frac{(d-1)(d-2)}{2} - p_a $$ {#eq:hpol-gotzmann-curve}
số hạng. Theo định lý Macaulay, mà ta không chứng minh, $r \geq d$. Vậy cận @eq:hpol-genus-bound đúng cả với mọi lược đồ con đóng có số chiều $1$ và trên mọi trường. Không có chứng minh nào về sau dùng đến điều này. Cận dưới thì không có: một đường cong phẳng cùng với $e$ điểm thêm vào có $p_a = \frac{(d-1)(d-2)}{2} - e$. Với các đường cong nguyên bậc $d \leq 7$, các cận được vẽ trong @fig:hpol-genus.

::: figure fig:hpol-genus {fig=g14-hpol-genus width=0.9}
Các cặp bậc và giống số học với $d \leq 7$. Các đường cong phẳng cho các điểm thuộc đường phía trên $\frac{(d-1)(d-2)}{2}$, và không có đường cong nguyên nào cho một điểm nằm cao hơn đường này. Trong đặc số $0$, các đường cong nguyên trong $\mathbb{P}^3$ không nằm trong mặt phẳng nào chỉ cho các điểm thuộc đường phía dưới hoặc thấp hơn đường này; đường phía dưới là cận Castelnuovo (@exr:hpol-castelnuovo). Các chấm thuộc đường phía dưới hoặc thấp hơn đường này là các cặp mà cận này cho phép. Những cặp có nhãn $(a, b)$ xuất hiện trên một mặt bậc hai trơn, với các đường cong kiểu $(a, b)$. Đối với các cặp khác, ở đây ta không quyết định chúng có xuất hiện hay không.
:::

Số $r$ có một ý nghĩa thứ hai. Nó là một cận chung cho chỉ số chính quy của mọi lược đồ con có đa thức $P$.

::: theorem thm:hpol-gotzmann (Gotzmann) {lean="none: một kết quả được phát biểu, không được chứng minh trong tập này"}
Cho $X \subseteq \mathbb{P}^n_k$ là một lược đồ con đóng khác rỗng trên một trường, và giả sử $P_X$ có dạng @eq:hpol-macaulay với $r$ số hạng. Khi đó bó iđêan $\mathcal{I}_X$ là $r$-chính quy.
:::

Định lý này cũng được phát biểu mà không có chứng minh. Kết quả này là của Gotzmann [@gotzmann1978]. Ta dùng phát biểu của Staal [@staal2020, sau Mệnh đề 2.3] và của Haiman và Sturmfels [@haimansturmfels2004, Mục 4]. Số $r$ là **số Gotzmann** của $P$. Theo @cor:sfin-equations và @prop:hpol-agreement, mỗi $X$ có đa thức này được xác định bởi các dạng bậc $r$, và $H_X(m) = P_X(m)$ với mọi $m \geq r - 1$.

::: example ex:hpol-gotzmann (Các số 4 và 6)
Đa thức $3z + 1$ có $r = 3 + 1 - 0 = 4$ số hạng. Đường bậc ba xoắn đã là $2$-chính quy (@ex:sfin-regularities). Nhưng hãy xét $X \subset \mathbb{P}^2$ gồm một đường bậc ba phẳng $V_+(f)$ và một điểm $k$-hữu tỉ $p$ của mặt phẳng không nằm trên đường đó. Lược đồ $X$ có cùng đa thức này. Iđêan của $X$ được sinh bởi $f\ell_1$ và $f\ell_2$, trong đó $\ell_1, \ell_2$ là các dạng tuyến tính xác định $p$. Vậy bậc $4$ là cần thiết, và cận là chặt. Đa thức $4z$ có $r = 4 + 3 - 1 = 6$ số hạng, mặc dù một đường cong cho bởi hai mặt bậc hai trong $\mathbb{P}^3$ được xác định bởi các dạng bậc $2$.
:::

Các số $b_j$ thu được từ $P$ theo từng bước: $b_1$ là bậc của $P$, và $P(z + 1) - \binom{z + 1 + b_1}{b_1}$ có cùng dạng với các số $b_2, \dots, b_r$. Phương thức Go sau đây thực hiện việc này. Nó trả lời “false” khi một hệ số cao nhất trở thành số âm.

```go file=examples/G14/hilbert/hilbert.go region=terms
// Terms returns the numbers b_1 >= b_2 >= ... >= b_r >= 0 for which p(m) is the sum of the r binomial coefficients
// C(m+b_j-j+1, b_j). The result is false if there are no such numbers.
func (p Poly) Terms() ([]int, bool) {
    var terms []int
    for len(p) > 0 {
        b := len(p) - 1
        if p[b] < 0 {
            return nil, false
        }
        terms = append(terms, b)
        values := make([]int, len(p))
        for m := range values {
            values[m] = p.At(m+1) - binomial(m+1+b, b)
        }
        p = Interpolate(values)
    }
    return terms, true
}
```

Với $3z + 1$, các bước đầu tiên cho ta $3(z+1) + 1 - (z + 2) = 2z + 2$, rồi $z + 2$, rồi $1$, và rồi $0$. Vậy các số là $1, 1, 1, 0$. Với $z^2 + 1$, phương thức không tìm thấy các số như vậy, và @exr:hpol-surface chỉ ra trực tiếp rằng không có lược đồ con đóng nào có đa thức này.

::: check chk:hpol-bounds

1. Một đường cong $X \subset \mathbb{P}^5$ là nguyên, có bậc $5$ trên một trường đóng đại số, và $P_X(m) = 5m - 6$. Điều này có thể xảy ra không?
2. Tính số Gotzmann của $2z + 2$ từ @eq:hpol-gotzmann-curve và từ phương thức trong bài. Hai đường thẳng chéo nhau có đa thức này. Bó iđêan của chúng có chính quy ở một bậc nhỏ hơn không?
3. Trong chứng minh của @lem:hpol-projection, ta chọn $Q$ nằm ngoài tiếp tuyến tại $x$. Điều gì có thể xảy ra tại $\pi(x)$ nếu $Q \in T$?
:::
