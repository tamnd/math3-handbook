---
title: Hàm mũ ma trận
source: content/A1-linear-algebra/09-markov-graphs-odes/05-matrix-exponential.md
source_hash: "32703094"
translator: agent
reviewed_by: ""
---

Phương trình $x' = ax$ có nghiệm $e^{at}x_0$. Liệu ta có thể viết nghiệm của $\mathbf{x}' = A\mathbf{x}$ dưới dạng $e^{tA}\mathbf{x}_0$, với một ma trận ở số mũ? Công thức @eq:dyn-solution cần một cơ sở gồm các vectơ riêng, và có những ma trận không có cơ sở như vậy, chẳng hạn phép trượt trong @sec:multiplicities. Mục này định nghĩa hàm mũ của mọi ma trận vuông bằng chuỗi lũy thừa của $e^x$, và chỉ ra rằng $e^{tA}\mathbf{x}_0$ là nghiệm duy nhất, với mọi $A$.

Ngoài các sự kiện đã liệt kê trong @sec:linear-odes, mục này dùng ba sự kiện về chuỗi từ giải tích:

- $e^x = \sum_{k=0}^{\infty} x^k/k!$, $\cos x = \sum_{k=0}^{\infty} (-1)^kx^{2k}/(2k)!$ và $\sin x = \sum_{k=0}^{\infty} (-1)^kx^{2k+1}/(2k+1)!$ với mọi số thực $x$;
- nếu $|u_k| \le v_k$ với mọi $k$ và $\sum v_k$ hội tụ thì $\sum u_k$ hội tụ;
- một chuỗi lũy thừa $\sum c_kt^k$ hội tụ với mọi $t$ thì có đạo hàm $\sum kc_kt^{k-1}$, lấy từng số hạng.

## Định nghĩa

::: definition def:matrix-exponential (Hàm mũ ma trận)
Ta gọi **hàm mũ ma trận** của một ma trận $A$ cỡ $n \times n$ là
$$ e^{A} = \sum_{k=0}^{\infty} \frac{A^k}{k!} = I + A + \frac{A^2}{2!} + \frac{A^3}{3!} + \cdots , $$ {#eq:dyn-exp}
trong đó chuỗi hội tụ theo từng phần tử. Với một số thực $t$, ta viết $e^{tA}$ cho hàm mũ của $tA$.
:::

::: lean def:matrix-exponential
:::

Chuỗi này hội tụ với mọi $A$. Gọi $m$ là độ lớn lớn nhất của một phần tử của $A$. Quy nạp theo $k$, mỗi phần tử của $A^k$ có độ lớn không quá $n^{k-1}m^k \le (nm)^k$: một phần tử của $A^{k+1} = A^kA$ là tổng của $n$ tích, mỗi tích có độ lớn không quá $(nm)^k \cdot m$. Vậy phần tử $(i, j)$ của số hạng $t^kA^k/k!$ có độ lớn không quá $(|t|nm)^k/k!$, và tổng của các số này là $e^{|t|nm}$. Theo sự kiện thứ hai, mỗi phần tử của @eq:dyn-exp hội tụ.

::: example ex:dyn-exp-examples (Bốn hàm mũ)
1. Với một ma trận đường chéo $D = \operatorname{diag}(d_1, \dots, d_n)$, các lũy thừa là $D^k = \operatorname{diag}(d_1^k, \dots, d_n^k)$, và chuỗi cho $e^{tD} = \operatorname{diag}(e^{td_1}, \dots, e^{td_n})$.
2. Với $N = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, ta có $N^2 = 0$, nên chuỗi dừng lại: $e^{tN} = I + tN = \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$.
3. Với $A = \lambda I + N$, các ma trận $\lambda I$ và $N$ giao hoán, và công thức nhị thức cho $A^k = \lambda^kI + k\lambda^{k-1}N$. Khi đó $e^{tA} = \sum_k \frac{t^k\lambda^k}{k!}I + \sum_{k \ge 1} \frac{t^k\lambda^{k-1}}{(k-1)!}N = e^{\lambda t}(I + tN)$. Ma trận $A$ không chéo hóa được, và các nghiệm của $\mathbf{x}' = A\mathbf{x}$ chứa $te^{\lambda t}$.
4. Với $J = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$, các lũy thừa lặp lại với chu kỳ 4: $J^2 = -I$, $J^3 = -J$, $J^4 = I$. Các số hạng bậc chẵn của chuỗi cho $(1 - t^2/2! + t^4/4! - \cdots)I = (\cos t)I$, và các số hạng bậc lẻ cho $(\sin t)J$. Vậy $e^{tJ} = \begin{bmatrix} \cos t & -\sin t \\ \sin t & \cos t \end{bmatrix}$, phép quay một góc $t$.
:::

Hàm mũ thứ tư giải thích @prop:dyn-rotation: ma trận quay-co giãn $C = aI + bJ$ có $e^{tC} = e^{at}e^{btJ}$, vì $aI$ giao hoán với $J$. @fig:exp-series cho thấy các tổng riêng của chuỗi tiến tới phép quay như thế nào.

::: figure fig:exp-series {fig=a1-exp-series width=0.65}
Các tổng riêng $S_N(t) = \sum_{k=0}^{N} t^kJ^k/k!$ của $e^{tJ}$, tác động lên $\mathbf{x}_0 = (1, 0)$, với $0 \le t \le 2\pi$ và $N = 2, 4, 8$ và 16. Nghiệm chính xác $e^{tJ}\mathbf{x}_0$ là đường tròn đơn vị (tô màu nhấn). Mỗi tổng riêng bám theo đường tròn khi $t$ nhỏ và rời khỏi nó càng muộn khi $N$ càng lớn; $S_{16}$ chỉ rời khỏi nó gần $t = 2\pi$.
:::

## Ma trận chéo hóa được

Với một ma trận chéo hóa được, ta không cần đến chuỗi. Hàm mũ suy ra từ các trị riêng, giống như các lũy thừa.

::: theorem thm:exp-diagonal (Hàm mũ của một ma trận chéo hóa được)
Nếu $A = PDP^{-1}$ với $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ thì
$$ e^{tA} = Pe^{tD}P^{-1}, \qquad e^{tD} = \operatorname{diag}(e^{\lambda_1 t}, \dots, e^{\lambda_n t}) . $$
:::

::: proof
Với mỗi $k$, $A^k = PD^kP^{-1}$ (@sec:diagonalization). Vậy các tổng riêng thỏa
$$ \sum_{k=0}^{N} \frac{t^kA^k}{k!} = P\Bigl(\sum_{k=0}^{N} \frac{t^kD^k}{k!}\Bigr)P^{-1} . $$
Mỗi phần tử của vế phải là một tổ hợp cố định của các phần tử của tổng ở giữa, với các hệ số lấy từ $P$ và $P^{-1}$, nên nó hội tụ tới cùng tổ hợp đó của các phần tử của $e^{tD}$. Khi $N \to \infty$, cả hai vế đều hội tụ, và $e^{tA} = Pe^{tD}P^{-1}$. Giá trị của $e^{tD}$ là trường hợp thứ nhất của @ex:dyn-exp-examples.
:::

::: lean thm:exp-diagonal
:::

::: example ex:dyn-exp-saddle (Hàm mũ của điểm yên ngựa)
Với $A = \begin{bmatrix} 1 & 1 \\ 4 & 1 \end{bmatrix}$ trong @ex:dyn-saddle, $P = \begin{bmatrix} 1 & 1 \\ 2 & -2 \end{bmatrix}$ và $P^{-1} = \frac14\begin{bmatrix} 2 & 1 \\ 2 & -1 \end{bmatrix}$. Khi đó
$$ e^{tA} = P\begin{bmatrix} e^{3t} & 0 \\ 0 & e^{-t} \end{bmatrix}P^{-1} = \begin{bmatrix} (e^{3t} + e^{-t})/2 & (e^{3t} - e^{-t})/4 \\ e^{3t} - e^{-t} & (e^{3t} + e^{-t})/2 \end{bmatrix} . $$
Cột thứ nhất của nó là nghiệm xuất phát từ $(1, 0)$ mà @ex:dyn-saddle đã tìm. Định thức của nó là $e^{2t}$, và $2 = \operatorname{tr} A$.
:::

## Nghiệm của $\mathbf{x}' = A\mathbf{x}$

::: theorem thm:linear-ode (Nghiệm của một hệ tuyến tính)
Với mọi ma trận thực $A$ cỡ $n \times n$ và mọi $\mathbf{x}_0 \in \mathbb{R}^n$, nghiệm duy nhất của $\mathbf{x}' = A\mathbf{x}$ với $\mathbf{x}(0) = \mathbf{x}_0$ là $\mathbf{x}(t) = e^{tA}\mathbf{x}_0$.
:::

::: proof
Mỗi phần tử của $e^{tA}$ là một chuỗi lũy thừa theo $t$ hội tụ với mọi $t$. Theo sự kiện thứ ba, đạo hàm của nó là chuỗi các đạo hàm:
$$ \frac{d}{dt}e^{tA} = \sum_{k \ge 1} \frac{kt^{k-1}A^k}{k!} = A\sum_{k \ge 1} \frac{t^{k-1}A^{k-1}}{(k-1)!} = Ae^{tA} . $$
Cùng phép tính đó với $A$ đặt bên phải cho $e^{tA}A$, nên $A$ và $e^{tA}$ giao hoán. Khi đó $\mathbf{x}(t) = e^{tA}\mathbf{x}_0$ có $\mathbf{x}' = Ae^{tA}\mathbf{x}_0 = A\mathbf{x}$, và $\mathbf{x}(0) = I\mathbf{x}_0 = \mathbf{x}_0$.

Quy tắc đạo hàm của tích đúng cho tích các hàm ma trận, lấy theo từng phần tử, miễn là ta giữ nguyên thứ tự các thừa số. Trước hết, $W(t) = e^{tA}e^{-tA}$ có $W' = Ae^{tA}e^{-tA} - e^{tA}Ae^{-tA} = 0$, vì $A$ giao hoán với $e^{tA}$. Vậy $W$ là hằng và $W(t) = W(0) = I$. Bây giờ cho $\mathbf{x}$ là một nghiệm bất kỳ, và đặt $\mathbf{z}(t) = e^{-tA}\mathbf{x}(t)$. Khi đó $\mathbf{z}' = -Ae^{-tA}\mathbf{x} + e^{-tA}A\mathbf{x} = \mathbf{0}$, nên $\mathbf{z}(t) = \mathbf{z}(0) = \mathbf{x}_0$. Nhân với $e^{tA}$: $\mathbf{x}(t) = e^{tA}e^{-tA}\mathbf{x}(t) = e^{tA}\mathbf{x}_0$.
:::

::: lean thm:linear-ode
:::

Chứng minh cho thấy $e^{-tA}$ là nghịch đảo của $e^{tA}$, nên $e^{tA}$ khả nghịch với mọi $A$ và $t$. Cùng ý tưởng đó cho $e^{(s+t)A} = e^{sA}e^{tA}$: với $s$ cố định, cả hai vế là các hàm ma trận theo $t$ mà các cột là nghiệm của $\mathbf{x}' = A\mathbf{x}$, và có cùng các cột tại $t = 0$. Vậy nghiệm tại thời điểm $s + t$ là nghiệm tại thời điểm $t$ xuất phát từ nghiệm tại thời điểm $s$. Ma trận $e^{hA}$ đẩy mỗi trạng thái tiến lên một khoảng thời gian $h$, và các mẫu $\mathbf{x}(0), \mathbf{x}(h), \mathbf{x}(2h), \dots$ chính là phép lặp $\mathbf{u}_{k+1} = e^{hA}\mathbf{u}_k$. Theo @thm:exp-diagonal, các trị riêng của $e^{hA}$ là các số $e^{h\lambda_i}$.

::: pitfall pit:dyn-exp-sum ($e^{A+B}$ không phải lúc nào cũng bằng $e^Ae^B$)
Với các số, $e^{a+b} = e^ae^b$. Với ma trận, đẳng thức này đúng khi $AB = BA$, nhưng không đúng nói chung: @exr:dyn-exp-sum đưa ra hai ma trận $2 \times 2$ với $e^{A+B} \ne e^Ae^B$. Ngoài ra, $e^{tA}$ không phải là ma trận gồm các số $e^{ta_{ij}}$. Chẳng hạn, ma trận không có hàm mũ là $I$, chứ không phải ma trận toàn số 1.
:::

## Tính hàm mũ

Với $tA$ nhỏ, vài số hạng của chuỗi đã cho $e^{tA}$ với độ chính xác đầy đủ. Với $tA$ lớn, các số hạng ban đầu tăng rồi sau đó triệt tiêu lẫn nhau. Với số $-20$, số hạng lớn nhất của $\sum (-20)^k/k!$ vào khoảng $4 \cdot 10^7$, trong khi $e^{-20} \approx 2 \cdot 10^{-9}$. Một sai số làm tròn $10^{-16}$ so với số hạng lớn nhất đã lớn hơn cả đáp số. [Co giãn và bình phương]{.idx} tránh các số hạng lớn nhờ quy tắc $e^{tA} = (e^{tA/2^s})^{2^s}$ [@molervanloan2003].

::: algorithm alg:expm (Co giãn và bình phương)
1. chọn $s \ge 0$ nhỏ nhất sao cho $B = tA/2^s$ có chuẩn $\max_i \sum_j |b_{ij}| \le \tfrac12$
2. $E \gets I + B + B^2/2! + \dots + B^{12}/12!$
3. lặp lại $s$ lần: $E \gets E^2$
4. trả về $E$
:::

```go file=examples/A1/ode/expm.go region=expm
s := 0
for x := math.Abs(t) * norm(a); x > 0.5; x /= 2 {
    s++ // halve until the norm of tA / 2^s is at most 1/2
}
b := scaled(a, t/math.Ldexp(1, s))
e, term := identity(n), identity(n)
for k := 1; k <= Terms; k++ {
    term = scaled(mul(term, b), 1/float64(k)) // B^k / k!
    addTo(e, term)
}
for range s {
    e = mul(e, e) // e^{2B} = e^B e^B
}
return e
```

Khi chuẩn của $B$ không quá $\tfrac12$, chuẩn của $B^k$ không quá $2^{-k}$, và các số hạng sau $B^{12}/12!$ làm thay đổi mỗi phần tử ít hơn $2^{-12}/13! \approx 4 \cdot 10^{-14}$. Mỗi lần bình phương làm bước thời gian tăng gấp đôi và cần một phép nhân ma trận, nên chi phí vào khoảng $12 + s$ phép nhân. Các phép thử của chương trình kiểm tra nó với @thm:exp-diagonal, với các phép quay $e^{tJ}$ và với $e^{tN} = I + tN$. Các chương trình trong thực tế thay đa thức Taylor bằng một hàm hữu tỉ tốt hơn, và chọn bậc của nó cùng $s$ theo chuẩn [@molervanloan2003].

::: check chk:dyn-exp
1. Tính $e^{tA}$ với $A = \begin{bmatrix} 2 & 0 \\ 0 & -3 \end{bmatrix}$ và với $A = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$.
2. $e^{0}$ bằng bao nhiêu với ma trận không, và $e^{tI}$ bằng bao nhiêu?
3. Chứng minh rằng $\det e^{tA} = e^{t\operatorname{tr} A}$ với $A$ chéo hóa được.
:::
