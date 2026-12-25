---
title: Phương pháp lũy thừa
source: content/C1-numerical-analysis/09-eigenvalue-computation/02-evc-power.md
source_hash: "2b75245d"
translator: agent
reviewed_by: ""
---

Cách đơn giản nhất để tìm một vectơ riêng là nhân với $A$ lặp đi lặp lại. A1 đã giới thiệu **phương pháp lũy thừa** này (@alg:power-method) và chứng minh rằng nó hội tụ khi một trị riêng lớn hơn ngặt về độ lớn so với các trị riêng khác (@prop:power-method). Trong mục này, chúng ta đo tốc độ bằng các góc, và chỉ ra rằng với các ma trận đối xứng, thương Rayleigh hội tụ nhanh gấp đôi vectơ.

## Phương pháp và tốc độ của nó

Sắp các trị riêng sao cho $\lvert \lambda_1 \rvert \ge \lvert \lambda_2 \rvert \ge \dots \ge \lvert \lambda_n \rvert$, và gọi $\lambda_1$ là trội nếu $\lvert \lambda_1 \rvert > \lvert \lambda_2 \rvert$. Mỗi bước nhân với $A$ rồi chuẩn hóa về độ dài 1. Thương Rayleigh $R(x) = x^{*} A x / x^{*} x$ của A1 (@def:eig-rayleigh) cho ước lượng của $\lambda_1$:

```go file=examples/C1/eigen/eigen.go region=power
mulVec(A, x, y)            // y = A x_k
rq = append(rq, dot(x, y)) // the Rayleigh quotient of the unit vector x_k
s := norm(y)
for i := range x {
    x[i] = y[i] / s // x_{k+1} = A x_k / ||A x_k||
}
```

Khối lượng mỗi bước là một phép nhân với $A$, nên phương pháp hợp với các ma trận thưa lớn. Với góc giữa hai đường thẳng, ta viết $\angle(x, v) \in [0, \pi/2]$, với $\cos \angle(x, v) = \lvert x^{*} v \rvert / (\lVert x \rVert \lVert v \rVert)$.

::: theorem thm:evc-power-rate (Tốc độ của phương pháp lũy thừa) {lean="none: chứng minh cần khai triển các bước lặp theo một cơ sở vectơ riêng và các cận của góc, và nó dài"}
Cho $A$ chéo hóa được với một trị riêng trội $\lambda_1$ và vectơ riêng $v_1$, và cho $x_0$ có một thành phần khác không $c_1$ theo $v_1$ trong cơ sở vectơ riêng. Khi đó các vectơ lặp $x_k$ của phương pháp lũy thừa thỏa mãn $\sin \angle(x_k, v_1) \le C \lvert \lambda_2 / \lambda_1 \rvert^{k}$ với một hằng số $C$ phụ thuộc vào $A$ và $x_0$. Nếu $A$ đối xứng thực, thì
$$ \tan \angle(x_k, v_1) \le \Bigl\lvert \frac{\lambda_2}{\lambda_1} \Bigr\rvert^{k} \tan \angle(x_0, v_1) . $$ {#eq:evc-power-tan}
:::

::: proof
Vectơ $x_k$ là một bội của $A^{k} x_0$. Theo @prop:power-method, $A^{k} x_0 = c_1 \lambda_1^{k} (v_1 + e_k)$ với $\lVert e_k \rVert \le K \lvert \lambda_2 / \lambda_1 \rvert^{k}$. Sin của góc giữa $v_1 + e_k$ và $v_1$ là khoảng cách từ $v_1 + e_k$ đến đường thẳng của $v_1$ chia cho $\lVert v_1 + e_k \rVert$. Nó nhiều nhất là $2 \lVert e_k \rVert / \lVert v_1 \rVert$ khi $\lVert e_k \rVert \le \lVert v_1 \rVert / 2$. Với hữu hạn các $k$ trước đó, sin nhiều nhất là 1, và một $C$ lớn hơn bao được chúng. Nếu $A$ đối xứng, lấy một cơ sở trực chuẩn gồm các vectơ riêng và $x_0 = \sum_i c_i v_i$. Khi đó $A^{k} x_0 = \sum_i c_i \lambda_i^{k} v_i$, và
$$ \tan \angle(A^{k} x_0, v_1) = \frac{\bigl( \sum_{i \ge 2} \lvert c_i \rvert^{2} \lvert \lambda_i \rvert^{2k} \bigr)^{1/2}}{\lvert c_1 \rvert \, \lvert \lambda_1 \rvert^{k}} \le \Bigl\lvert \frac{\lambda_2}{\lambda_1} \Bigr\rvert^{k} \frac{\bigl( \sum_{i \ge 2} \lvert c_i \rvert^{2} \bigr)^{1/2}}{\lvert c_1 \rvert} , $$
và phân số cuối cùng là $\tan \angle(x_0, v_1)$.
:::

@fig:evc-power-vectors cho thấy trường hợp đối xứng trong mặt phẳng, với tỉ số $\frac{1}{2}$. Mỗi bước giảm một nửa tang của góc đến $v_1$.

::: figure fig:evc-power-vectors {fig=c1-evc-power-vectors width=0.45}
Phương pháp lũy thừa cho ma trận đối xứng $2 \times 2$ có các trị riêng 2 và 1 và các vectơ riêng ở $30^\circ$ và $120^\circ$. Từ $x_0 = (0, 1)$, các vectơ lặp đơn vị $x_1, \dots, x_6$ quay dần về phía $v_1$.
:::

## Thương Rayleigh của một ma trận đối xứng

Với một ma trận đối xứng, thương chính xác hơn vectơ. A1 đã chỉ ra điều này cho một vectơ gần $v_1$; đây là dạng toàn cục.

::: theorem thm:evc-rayleigh-symmetric (Độ chính xác bậc hai của thương Rayleigh)
Cho $A$ đối xứng thực với các trị riêng $\lambda_1, \dots, \lambda_n$ và các vectơ riêng trực chuẩn $v_1, \dots, v_n$, và cho $\theta = \angle(x, v_j)$ với một $j$ nào đó. Khi đó
$$ \lvert R(x) - \lambda_j \rvert \le (\lambda_{\max} - \lambda_{\min}) \sin^{2} \theta . $$ {#eq:evc-rayleigh-error}
Vậy trong phương pháp lũy thừa $\lvert R(x_k) - \lambda_1 \rvert \le (\lambda_{\max} - \lambda_{\min}) \tan^{2} \angle(x_0, v_1) \, \lvert \lambda_2 / \lambda_1 \rvert^{2k}$.
:::

::: proof
Viết $x = \sum_i c_i v_i$ với $\lVert x \rVert = 1$, nên $\lvert c_j \rvert = \cos\theta$ và $\sum_{i \ne j} c_i^{2} = \sin^{2}\theta$. Khi đó
$$ R(x) - \lambda_j = \sum_i c_i^{2} \lambda_i - \lambda_j \sum_i c_i^{2} = \sum_{i \ne j} c_i^{2} (\lambda_i - \lambda_j) , $$
và mỗi $\lvert \lambda_i - \lambda_j \rvert \le \lambda_{\max} - \lambda_{\min}$. Với phương pháp lũy thừa, dùng $\sin \le \tan$ và @eq:evc-power-tan.
:::

::: lean thm:evc-rayleigh-symmetric
:::

@fig:evc-power chạy phương pháp trên một ma trận đối xứng $6 \times 6$ có các trị riêng $10, 8, 5, 3, 2, 1$. Góc giảm theo hệ số $0.8$ mỗi bước và sai số của thương giảm theo hệ số $0.64$, đúng như hai định lý dự đoán. Mười bước cho một chữ số của vectơ và hai chữ số của trị riêng.

::: figure fig:evc-power {fig=c1-evc-power width=0.8}
Phương pháp lũy thừa cho $A = Q \operatorname{diag}(10, 8, 5, 3, 2, 1) Q^{\mathsf T}$ từ $x_0 = (1, \dots, 1)$. Màu đen: góc giữa $x_k$ và $v_1$. Màu nhấn: sai số của thương Rayleigh. Các đường nét đứt có độ dốc $0.8$ và $0.64$ mỗi bước.
:::

Với một ma trận không đối xứng, các số hạng sai số bậc một theo $\sin\theta$ không triệt tiêu nhau. Khi đó thương chỉ hội tụ với tốc độ $\lvert \lambda_2/\lambda_1 \rvert$ của vectơ.

## Khi phương pháp thất bại

Giả thiết $\lvert \lambda_1 \rvert > \lvert \lambda_2 \rvert$ là thiết yếu. A1 đã chỉ ra hai trường hợp thất bại (@ex:eig-power-fail). Nếu $\lambda_2 = -\lambda_1$, các vectơ lặp chẵn và lẻ hội tụ đến hai vectơ khác nhau, và nói chung không vectơ nào là vectơ riêng (@exr:evc-power-opposite). Nếu một ma trận thực có một cặp trị riêng phức trội $r e^{\pm i\phi}$, các vectơ lặp thực quay trong mặt phẳng của hai vectơ riêng và không bao giờ ổn định. Cả hai trường hợp cần một phương pháp làm việc trên hai vectơ cùng lúc, điều này dẫn đến Mục 4.

Nếu $c_1 = 0$ chính xác, các vectơ lặp nằm lại trong bao tuyến tính của $v_2, \dots, v_n$ trong số học chính xác. Trong dấu phẩy động, các sai số làm tròn mang một thành phần theo $v_1$ trở lại, và thành phần đó rồi lớn dần. Một điểm khởi đầu ngẫu nhiên làm $c_1 = 0$ thành một biến cố có xác suất không.

::: pitfall pit:evc-power-stop
Đừng dừng khi hai thương Rayleigh liên tiếp trùng nhau. Nếu $\lvert \lambda_2/\lambda_1 \rvert = 0.999$, chúng trùng nhau đến sáu chữ số từ lâu trước khi vectơ đúng. Hãy dừng theo phần dư $\lVert A x_k - R(x_k) x_k \rVert$, và nhớ từ @pit:evc-small-residual điều mà nó chặn được và không chặn được.
:::

::: check chk:evc-power
1. Các trị riêng là $4, 3.9, 1$. Khoảng bao nhiêu bước của phương pháp lũy thừa thì được thêm một chữ số của vectơ?
2. Với $\tan\angle(x_0, v_1) = 1$ và $\lvert \lambda_2/\lambda_1 \rvert = \frac{1}{2}$, hãy chặn góc sau 10 bước với một ma trận đối xứng.
3. Vì sao phương pháp lũy thừa thất bại với một phép quay mặt phẳng một góc $90^\circ$?
:::
