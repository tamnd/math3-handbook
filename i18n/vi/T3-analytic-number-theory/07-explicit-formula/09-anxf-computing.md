---
title: "Tính toán với các không điểm"
source: content/T3-analytic-number-theory/07-explicit-formula/09-anxf-computing.md
source_hash: "cd132ebe"
translator: agent
reviewed_by: ""
---

Các lần đổi dấu của $Z(t)$ trong @alg:anzf-sign-changes cho một danh sách các không điểm trên đường tới hạn. Danh sách này có đầy đủ không? Nó có thể bỏ sót một cặp không điểm gần nhau, hoặc một không điểm ở ngoài đường tới hạn. Số đếm $N(T)$ trả lời câu hỏi này.

::: algorithm alg:anxf-zero-count (Đếm các không điểm tới một độ cao)
**Đầu vào:** một số $T \ge 14$ không phải là độ cao của một không điểm.

1. Đặt $M = 5 \sqrt T \log T$, $\sigma = 2$, $v = \zeta(2 + iT)$, và gọi $\alpha \in (-\frac\pi2, \frac\pi2)$ là acgumen của $v$.
2. Chừng nào còn $\sigma > \frac12$:
   | Thay $\sigma$ bằng $\sigma - \frac{|v|}{2M}$, hoặc bằng $\frac12$ nếu số này nhỏ hơn $\frac12$.
   | Đặt $w = \zeta(\sigma + iT)$. Cộng acgumen của $\frac wv$ vào $\alpha$, và đặt $v = w$.
3. Tính $n = 1 + \frac{\vartheta(T) + \alpha}{\pi}$.

**Đầu ra:** $N(T)$, số nguyên gần $n$ nhất.
:::

Với $\frac12 \le \sigma \le 2$ và $t \ge 14$, ta có
$$ |\zeta'(\sigma + it)| \le 5 \sqrt t \log t . $$ {#eq:anxf-slope}
Ta lấy đạo hàm công thức của @thm:anzf-zeta-em với $K = 0$ và $N = \lceil t \rceil$. Tổng cho không quá $2 \sqrt N \log N$. Phần dư cho không quá $(t + 2)(\log N + 2) N^{-1/2}$, và các số hạng khác nhỏ. Vậy trong một bước, $\zeta$ thay đổi không quá $\frac{|v|}{2}$, số $\frac wv$ có phần thực dương, và acgumen của nó là độ biến thiên thật. Không có gì bị bỏ sót giữa các điểm mẫu.

```go file=examples/T3/explicit/zeros.go region=argument
sigma, v := 2.0, zeta.Zeta(complex(2, T))
angle := cmplx.Phase(v) // on the line σ = 2 the real part of ζ is positive
for M := SlopeBound(T); sigma > 0.5; steps++ {
    if steps == 1e6 {
        return 0, steps, ErrSmall
    }
    sigma = math.Max(sigma-cmplx.Abs(v)/(2*M), 0.5)
    w := zeta.Zeta(complex(sigma, T))
    angle += cmplx.Phase(w / v) // |w - v| <= |v|/2, so this is the change of the argument
    v = w
}
return angle / math.Pi, steps, nil
```

Với $T = 1000$, chương trình cần $3493$ bước và tìm được $N(1000) = 649$. Số $n$ là một số nguyên với sai lệch không quá $10^{-9}$. Phép tìm các lần đổi dấu cho $649$ không điểm. Vậy mọi không điểm với $0 < \gamma_\rho \le 1000$ đều là không điểm đơn và nằm trên đường tới hạn. Bằng cách tương tự, mười không điểm tới độ cao $50$ trong Chương 2 là tất cả các không điểm tới độ cao đó. Đây là một chứng minh, không kể sai số làm tròn: chương trình không đưa ra cận cho sai số của các số dấu phẩy động mà nó dùng.

## Các số nguyên tố từ một danh sách các không điểm

::: algorithm alg:anxf-psi-from-zeros (ψ từ một danh sách các không điểm)
**Đầu vào:** một số $x > 1$ và các độ cao $\gamma_1, \dots, \gamma_n$ của các không điểm đầu tiên $\frac12 + i\gamma_j$.

1. Đặt $S = x - \log 2\pi - \frac12 \log(1 - x^{-2})$.
2. Với $j = 1, \dots, n$, đặt $\rho = \frac12 + i\gamma_j$ và trừ $2 \operatorname{Re} \frac{x^\rho}{\rho}$ khỏi $S$.

**Đầu ra:** $S$, một xấp xỉ của $\psi_0(x)$ theo @thm:anxf-explicit.
:::

```go file=examples/T3/explicit/psi.go region=psi
sum := x - math.Log(2*math.Pi) - math.Log(1-1/(x*x))/2
for _, g := range gammas {
    sum -= Wave(x, g)
}
return sum
```

Bảng trong @ex:anxf-table do chương trình này tạo ra. Số hạng sai số của nó không có hằng số tường minh, nên chương trình không chứng minh điều gì về $\psi$. Với một trọng số trơn, ta được một chứng minh. Ta lấy trung bình của $\psi(x e^u)$ theo $u = u_1 + \dots + u_m$, trong đó mỗi $u_j$ chạy trên $[-\delta, \delta]$. Các sai số trong @eq:anxf-truncated bị chặn ở đây, nên ta có thể lấy trung bình của @eq:anxf-explicit theo từng số hạng. Phép lấy trung bình này nhân số hạng của $\rho$ với $\big( \frac{\sinh \delta\rho}{\delta\rho} \big)^m$. Môđun của thừa số này không vượt quá $\big( \frac{\cosh \delta}{\delta |\gamma_\rho|} \big)^m$, nên các không điểm ở trên độ cao $T$ đóng góp không quá
$$ x \, \Big( \frac{\cosh \delta}{\delta T} \Big)^m \, T \sum_{|\gamma_\rho| > T} \frac{1}{\gamma_\rho^2} . $$ {#eq:anxf-smooth-tail}
Ta biết tổng cuối cùng mà không cần các không điểm ở trên $T$ (@exr:anxf-square-sum). Với mọi không điểm tới $1000$, nó nhỏ hơn $0.0020$.

Nếu không có lũy thừa nguyên tố nào nằm giữa $x e^{-m\delta}$ và $x e^{m\delta}$, thì trung bình này chính là $\psi(x)$. Chẳng hạn, không có lũy thừa nguyên tố nào nằm giữa $19$ và $23$. Với $m = 6$, $x = \sqrt{19 \cdot 23} = 20.905$ và $649$ cặp, chương trình tìm được $\psi(x) = 19.26566$, và cận của sai số là $2.5 \cdot 10^{-6}$. Giữa $199$ và $211$, lựa chọn tốt nhất $m = 11$ cho $0.0084$. Nhưng giữa $997$ và $1009$, lựa chọn tốt nhất $m = 2$ chỉ cho $217$: khoảng cách này quá ngắn đối với các không điểm tới $1000$. Để thấy từng số nguyên tố ở gần $x$, ta cần các không điểm tới một độ cao lớn hơn $x$ một chút.

Cũng với ý tưởng này, ta tính được $\pi(x)$. Lagarias và Odlyzko chứng tỏ rằng một trọng số trơn, các không điểm hoặc các giá trị của $\zeta$ tới một độ cao gần $\sqrt x$, và một phép sàng trong một khoảng ngắn quanh $x$ là đủ [@lagariasodlyzko1987]. Thời gian khoảng $x^{1/2}$, trong khi các phương pháp tốt nhất dùng sàng và tổ hợp cần khoảng $x^{2/3}$. Platt đã tính $\pi(10^{24})$ theo cách này, không cần giả thuyết nào [@platt2015].

::: check chk:anxf-computing
1. Vì sao độ dài bước trong @alg:anxf-zero-count phải phụ thuộc vào $|\zeta(\sigma + iT)|$?
2. Phép tìm các lần đổi dấu cho $27$ không điểm tới $T = 100$. Bạn kết luận gì?
3. Vì sao @alg:anxf-psi-from-zeros không chứng minh một giá trị của $\psi(x)$?
:::
