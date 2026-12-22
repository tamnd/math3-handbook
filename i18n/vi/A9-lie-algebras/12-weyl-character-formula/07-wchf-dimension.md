---
title: "Công thức số chiều Weyl"
source: content/A9-lie-algebras/12-weyl-character-formula/07-wchf-dimension.md
source_hash: "82e1191a"
translator: agent
reviewed_by: ""
---

Số chiều của $L(\lambda)$ là tổng các hệ số của đặc trưng của nó. Vậy ta muốn đặt $e^\mu = 1$ với mọi $\mu$ trong công thức đặc trưng. Nhưng khi đó cả hai tổng đan dấu trở thành $0$, vì $W$ có số phần tử mang dấu $+$ bằng số phần tử mang dấu $-$. Ta tiến đến điểm này dọc theo hướng của $\rho$.

::: theorem thm:wchf-dimension (Công thức số chiều Weyl) {lean="none: needs the Weyl character formula, which Mathlib does not have"}
Cho $\lambda \in \Lambda^+$. Khi đó
$$ \dim L(\lambda) = \prod_{\alpha \in \Phi^+} \frac{(\lambda + \rho, \alpha)}{(\rho, \alpha)} = \prod_{\alpha \in \Phi^+} \frac{\langle\lambda + \rho, \alpha\rangle}{\langle\rho, \alpha\rangle} . $$ {#eq:wchf-dimension}
:::

::: proof
Đây là **công thức số chiều Weyl**. Kế hoạch là thay $e^\mu$ bằng số $e^{t(\mu, \rho)}$. Với cách chọn đặc biệt này cả hai tổng đan dấu đều là tích, theo đồng nhất thức mẫu thức. Rồi ta cho $t \to 0$.

*Hai đồng cấu.* Với $\nu \in E$ và $t \in \mathbb{R}$ cho $\psi_{\nu,t} : \mathbb{Z}[\tfrac12\Lambda] \to \mathbb{R}$ là đồng cấu vành với $\psi_{\nu,t}(e^\mu) = e^{t(\mu, \nu)}$, trong đó bây giờ vế phải là một giá trị của hàm mũ. Nó tồn tại, vì $e^{t(\mu + \mu', \nu)} = e^{t(\mu, \nu)}e^{t(\mu', \nu)}$. Cho $\nu \in \Lambda$. Dạng bất biến dưới $W$, và $\varepsilon(w) = \varepsilon(w^{-1})$. Vậy
$$ \psi_{\rho,t}(A_\nu) = \sum_{w \in W} \varepsilon(w)e^{t(w\nu, \rho)} = \sum_{w \in W} \varepsilon(w^{-1})e^{t(w^{-1}\rho, \nu)} = \psi_{\nu,t}(A_\rho) . $$
Áp dụng $\psi_{\nu,t}$ vào đồng nhất thức mẫu thức:
$$ \psi_{\rho,t}(A_\nu) = \prod_{\alpha \in \Phi^+} \bigl(e^{t(\nu, \alpha)/2} - e^{-t(\nu, \alpha)/2}\bigr) . $$ {#eq:wchf-specialized}

*Thương.* Áp dụng $\psi_{\rho,t}$ vào $A_\rho \cdot \operatorname{ch} L(\lambda) = A_{\lambda + \rho}$ và dùng @eq:wchf-specialized với $\nu = \rho$ và với $\nu = \lambda + \rho$. Với $\alpha \in \Phi^+$ ta có $(\rho, \alpha) > 0$. Vậy với $t \neq 0$ không thừa số nào của $\psi_{\rho,t}(A_\rho)$ là $0$, và ta có thể chia:
$$ \sum_{\mu} m_\lambda(\mu)\, e^{t(\mu, \rho)} = \prod_{\alpha \in \Phi^+} \frac{e^{t(\lambda + \rho, \alpha)/2} - e^{-t(\lambda + \rho, \alpha)/2}}{e^{t(\rho, \alpha)/2} - e^{-t(\rho, \alpha)/2}} . $$ {#eq:wchf-principal}

*Giới hạn.* Vế trái là một tổng hữu hạn các hàm liên tục theo $t$. Khi $t \to 0$ nó dần đến $\sum_\mu m_\lambda(\mu) = \dim L(\lambda)$. Với $a$ thực, thương $(e^{ta/2} - e^{-ta/2})/t$ dần đến $a$. Vậy mỗi thừa số ở vế phải dần đến $(\lambda + \rho, \alpha)/(\rho, \alpha)$. Dạng thứ hai của tích suy ra khi ta nhân tử thức và mẫu thức với $2/(\alpha, \alpha)$.
:::

Hướng là quan trọng đối với chứng minh. Một hướng $\nu$ thỏa mãn $(\nu, \alpha) = 0$ với một nghiệm $\alpha$ nào đó sẽ làm cho mẫu thức bằng $0$ với mọi $t$. Vectơ $\rho$ nằm trong buồng cơ bản, và nó cho một tích ở cả hai vế.

## Hạng hai

Cho $\alpha = \sum_j a_j\alpha_j$ là một nghiệm dương và $\lambda = \sum p_j\omega_j$. Đặt $d_j = \tfrac12(\alpha_j, \alpha_j)$. Khi đó $(\omega_j, \alpha_j) = d_j$ và $(\omega_i, \alpha_j) = 0$ với $i \neq j$, nên
$$ (\lambda + \rho, \alpha) = \sum_{j=1}^{\ell} (p_j + 1)a_jd_j . $$ {#eq:wchf-pairing}

::: example ex:wchf-dimension-rank-two (Ba công thức)
Viết $A = a + 1$ và $B = b + 1$ với $\lambda = (a, b)$.

- $A_2$: mọi $d_j$ bằng nhau, và các nghiệm cho $A$, $B$ và $A + B$. Tại $\lambda = 0$ chúng là $1$, $1$, $2$. Vậy $\dim L(a, b) = \tfrac12AB(A + B)$, và điều này chứng minh @eq:wchf-sl3-dimension.
- $B_2$: $d_1 = 2$ và $d_2 = 1$. Các nghiệm $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$ và $\alpha_1 + 2\alpha_2$ cho $2A$, $B$, $2A + B$ và $2A + 2B$. Vậy
$$ \dim L(a, b) = \tfrac16AB(A + B)(2A + B) . $$
- $G_2$: $d_1 = 1$ và $d_2 = 3$. Các nghiệm $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$, $2\alpha_1 + \alpha_2$, $3\alpha_1 + \alpha_2$ và $3\alpha_1 + 2\alpha_2$ cho
$$ \dim L(a, b) = \tfrac1{120}AB(A + B)(A + 2B)(A + 3B)(2A + 3B) . $$ {#eq:wchf-g2-dimension}

Với $B_2$ điều này cho $\dim L(1, 0) = 5$, $\dim L(0, 1) = 4$ và $\dim L(0, 2) = 10$. Đó là môđun vectơ, môđun spin và môđun phụ hợp của $\mathfrak{so}_5$. Công thức cũng cho $\dim L(1, 1) = 16$ và $\dim L(2, 0) = 14$. Với $G_2$ ta được $7$, $14$, $27$ và $64$ tại $(1, 0)$, $(0, 1)$, $(2, 0)$ và $(1, 1)$. @fig:wchf-g2-27 cho thấy các trọng của môđun có số chiều $27$.
:::

::: figure fig:wchf-g2-27 {fig=a9-wchf-g2-27 width=0.8}
$19$ trọng của môđun $L(2, 0)$ của $G_2$ cùng các bội của chúng. Các nghiệm ngắn nhân đôi và các nghiệm dài có bội $1$, các nghiệm ngắn có bội $2$, và $0$ có bội $3$. Số chiều là $6 + 6 + 6 \cdot 2 + 3 = 27$.
:::

Với $\mathfrak{sl}_n$ cho $\lambda + \rho = \sum l_i\varepsilon_i$ với $l_1 > \dots > l_n$. Khi đó $\langle\lambda + \rho, \varepsilon_i - \varepsilon_j\rangle = l_i - l_j$ và $\langle\rho, \varepsilon_i - \varepsilon_j\rangle = j - i$. Vậy
$$ \dim L(\lambda) = \prod_{1 \leq i < j \leq n} \frac{l_i - l_j}{j - i} . $$ {#eq:wchf-sl-n-dimension}

## Các đại số ngoại lệ

::: algorithm alg:wchf-dimension (Công thức số chiều Weyl)
Đầu vào: các số nguyên $\langle\alpha_i, \alpha_j\rangle$ và một trọng trội $\lambda = \sum p_j\omega_j$. Đầu ra: $\dim L(\lambda)$.

1. Tìm các nghiệm dương $\alpha = \sum a_j\alpha_j$ và các số $d_j$ sai khác một thừa số chung.
2. Với mỗi $\alpha$ tính $\sum (p_j + 1)a_jd_j$ và $\sum a_jd_j$, và nhân các thương của chúng.
:::

```go file=examples/A9/characters/characters.go region=dimension
d := big.NewRat(1, 1)
for _, alpha := range s.positive {
    numerator, denominator := 0, 0
    for j, a := range alpha {
        numerator += (lambda[j] + 1) * a * s.lengths[j] // (lambda + rho, alpha)
        denominator += a * s.lengths[j]                 // (rho, alpha)
    }
    d.Mul(d, big.NewRat(int64(numerator), int64(denominator)))
}
return d
```

Tích là một số nguyên, nhưng các tích riêng không nhất thiết là số nguyên. Vậy chương trình dùng các phân số. Nó cho các số chiều của các môđun $L(\omega_i)$ của năm đại số ngoại lệ trong @fig:wchf-dimensions, với cách đánh số của Chương 9.

::: figure fig:wchf-dimensions {fig=a9-wchf-dimensions width=0.98}
Số chiều của các môđun $L(\omega_i)$ của các đại số Lie đơn ngoại lệ. Mỗi số đứng tại đỉnh $i$ của sơ đồ Dynkin, và số nhỏ là $i$. Các đỉnh được đánh dấu thuộc về các môđun phụ hợp, có các số chiều $14$, $52$, $78$, $133$ và $248$.
:::

Các môđun nhỏ nhất không tầm thường có các số chiều $7$, $26$, $27$, $56$ và $248$, với $G_2$, $F_4$, $E_6$, $E_7$ và $E_8$. Bốn số đầu thuộc về $\omega_1$ của $G_2$, $\omega_4$ của $F_4$, $\omega_1$ và $\omega_6$ của $E_6$, và $\omega_7$ của $E_7$. Với $E_8$ môđun nhỏ nhất là môđun phụ hợp, có trọng cao nhất $\omega_8$. Môđun cơ bản tiếp theo là $L(\omega_1)$, có số chiều $3875$. Đây là các giá trị tại các trọng cơ bản, và như thế là đủ: nếu $\lambda = \lambda' + \omega_i$ với $\lambda' \in \Lambda^+$, thì mỗi thừa số của @eq:wchf-dimension với $\lambda$ ít nhất bằng thừa số với $\omega_i$.

::: check chk:wchf-dimension
1. Tìm số chiều của $L(3, 0)$ với $G_2$.
2. Với $\mathfrak{sl}_2$ hãy viết công thức của định lý và @eq:wchf-principal.
3. $\dim L(k\rho)$ phụ thuộc vào số nguyên $k \geq 0$ như thế nào?
:::
