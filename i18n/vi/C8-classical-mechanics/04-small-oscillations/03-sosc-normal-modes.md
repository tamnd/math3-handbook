---
title: "Các dao động chuẩn"
source: content/C8-classical-mechanics/04-small-oscillations/03-sosc-normal-modes.md
source_hash: "4491baea"
translator: agent
reviewed_by: ""
---

Các phương trình $T_0q'' + U_0q = 0$ buộc mọi tọa độ với nhau. Mục này tìm các tọa độ mà trong đó chúng tách thành $n$ phương trình riêng rẽ.

## Các chuyển động có một hình dạng

Ta tìm một chuyển động trong đó mọi tọa độ dao động cùng nhịp: $q(t) = \cos(\nu t)\,s$ với một cột cố định $s \ne 0$. Ta đặt nó vào @eq:sosc-linear và được
$$ U_0s = \nu^2\,T_0s . $$ {#eq:sosc-generalized}
Vậy $\lambda = \nu^2$ phải là một nghiệm của
$$ \det(U_0 - \lambda T_0) = 0 , $$ {#eq:sosc-secular}
một phương trình đa thức bậc $n$ theo $\lambda$. Ma trận $T_0^{-1}U_0$ nói chung không đối xứng, nhưng các nghiệm là thực, và có đủ các cột $s$.

::: theorem thm:sosc-normal-modes (Các dao động chuẩn)
Cho $T_0$ và $U_0$ là các ma trận thực đối xứng cỡ $n \times n$, và cho $T_0$ xác định dương. Có các số thực $\lambda_1 \le \lambda_2 \le \dots \le \lambda_n$ và một cơ sở $s_1, \dots, s_n$ của $\mathbb{R}^n$ với
$$ s_j \cdot T_0s_k = \begin{cases} 1 & \text{nếu } j = k , \\ 0 & \text{nếu } j \ne k , \end{cases} \qquad U_0s_k = \lambda_k\,T_0s_k . $$ {#eq:sosc-orthogonal}
Các số $\lambda_k$ là các nghiệm của @eq:sosc-secular kể cả bội. Với $q = \sum_k y_ks_k$ các phần bậc hai là
$$ T_2 = \tfrac12\sum_k (y_k')^2 , \qquad U_2 = \tfrac12\sum_k \lambda_ky_k^2 , $$ {#eq:sosc-diagonal}
và các phương trình $T_0q'' + U_0q = 0$ trở thành $y_k'' = -\lambda_ky_k$ với $k = 1, \dots, n$. Nếu $U_0$ xác định dương, thì mọi $\lambda_k$ đều dương.
:::

::: lean thm:sosc-normal-modes
:::

Bạn chứng minh điều này trong @exr:sosc-normal-modes. Ý tưởng là dùng $x \cdot T_0y$ làm tích trong. Viết $T_0 = CC^{\mathsf T}$ với nhân tử Cholesky $C$. Trong các tọa độ $x = C^{\mathsf T}q$ động năng là $\frac12\lVert x'\rVert^2$, và thế năng có ma trận đối xứng
$$ A = C^{-1}U_0C^{-\mathsf T} . $$ {#eq:sosc-reduced}
Định lý phổ (@thm:spectral-real) cho một cơ sở trực chuẩn gồm các vectơ riêng của $A$, và $C^{-\mathsf T}$ đưa nó trở lại cơ sở $s_1, \dots, s_n$.

So sánh điều này với @thm:inv-simultaneous-diagonal: hai toán tử chéo hóa được chỉ có một cơ sở chung gồm các vectơ riêng nếu chúng giao hoán. Hai dạng toàn phương không cần phải giao hoán. Nhưng khi không có một dạng xác định dương thì định lý có thể sai: $\frac12(x^2 - y^2)$ và $xy$ không có cơ sở chung nào làm chúng thành dạng chéo (@exr:sosc-two-forms).

@fig:sosc-ellipses cho thấy định lý với con lắc kép. Dọc theo $s_1$ và $s_2$ hai elip có các tiếp tuyến song song, vì $U_0s$ và $T_0s$ là các vectơ pháp tuyến ở đó.

::: figure fig:sosc-ellipses {fig=c8-sosc-ellipses width=0.95}
Các elip $q \cdot T_0q = 1$ (động năng) và $q \cdot U_0q = 1$ (thế năng) của con lắc kép. (a) Theo các góc $q = (\theta_1, \theta_2)$. Mỗi đường nét đứt dọc theo $s_1$ hoặc $s_2$ gặp cả hai elip tại các điểm có tiếp tuyến song song. (b) Trong các tọa độ $y_1, y_2$ elip thứ nhất là đường tròn đơn vị, và elip thứ hai có các trục nằm dọc theo các trục tọa độ, với các bán trục $1/\nu_1$ và $1/\nu_2$.
:::

## Ba loại dao động

Phương trình $y'' = -\lambda y$ có ba loại nghiệm:
$$ y = \begin{cases} A\cos(\nu t - \delta) & \text{nếu } \lambda = \nu^2 > 0 , \\ a + bt & \text{nếu } \lambda = 0 , \\ ae^{\kappa t} + be^{-\kappa t} & \text{nếu } \lambda = -\kappa^2 < 0 . \end{cases} $$ {#eq:sosc-three-kinds}

::: definition def:sosc-normal-mode (Dao động chuẩn)
Một **dao động chuẩn** của hệ tuyến tính hóa là một chuyển động $q(t) = A\cos(\nu t - \delta)\,s$ với $\nu > 0$ và $U_0s = \nu^2T_0s$, $s \ne 0$. Cột $s$ là hình dạng của dao động chuẩn.
:::

::: lean def:sosc-normal-mode
:::

::: definition def:sosc-normal-frequency (Tần số chuẩn)
Các số $\nu_k = \sqrt{\lambda_k}$ với các nghiệm dương $\lambda_k$ của @eq:sosc-secular là các **tần số chuẩn** của hệ tại vị trí cân bằng. Một tên khác là tần số đặc trưng.
:::

::: lean def:sosc-normal-frequency
:::

::: definition def:sosc-zero-mode (Dao động không)
Một **dao động không** là một cột $s \ne 0$ với $U_0s = 0$. Khi đó $\lambda = 0$ là một nghiệm của @eq:sosc-secular, và $q(t) = (a + bt)s$ là một chuyển động của hệ tuyến tính hóa với mọi số $a$ và $b$.
:::

::: lean def:sosc-zero-mode
:::

Theo @eq:sosc-congruence các tần số không phụ thuộc vào bản đồ: nếu $\tilde{q} = Jq$, thì $\det(U_0 - \lambda T_0) = (\det J)^2\det(\tilde{U}_0 - \lambda\tilde{T}_0)$. Chu kỳ của dao động chuẩn là $2\pi/\nu$.

Nếu $U_0$ xác định dương, thì mọi chuyển động của hệ tuyến tính hóa là một tổng của $n$ dao động chuẩn. Theo @eq:sosc-diagonal mỗi dao động chuẩn giữ năng lượng riêng $\frac12(y_k'^2 + \nu_k^2y_k^2)$ của nó, và không có năng lượng nào chuyển từ dao động chuẩn này sang dao động chuẩn khác. Điểm xuất phát xác định các biên độ: theo @eq:sosc-orthogonal, $y_k(0) = s_k \cdot T_0q(0)$ và $y_k'(0) = s_k \cdot T_0q'(0)$.

Nếu hai nghiệm bằng nhau, $\lambda_k = \lambda_{k+1}$, thì mỗi tổ hợp của $s_k$ và $s_{k+1}$ lại là hình dạng của một dao động chuẩn. Một ví dụ là con lắc cầu, có thể đu trong mỗi mặt phẳng thẳng đứng.

Nếu một $\lambda_k$ âm, thì một độ lệch ban đầu nhỏ dọc theo $s_k$ tăng như $e^{\kappa t}$ trong hệ tuyến tính. Điều này xảy ra tại hai vị trí cân bằng của con lắc kép với một thanh hướng lên. Hai kết quả của Mục 4.1 không bao gồm chúng. Nhưng tuyến tính hóa có trị riêng $\kappa > 0$, nên cả hai cũng không ổn định trong hệ phi tuyến (@exr:lzn-unstable-not-stable).

::: pitfall pit:sosc-zero-mode (Dao động không thật ra không dao động)
Với $\lambda = 0$ nghiệm là $a + bt$, không tuần hoàn khi $b \ne 0$, và không bị chặn. Hệ đầy đủ có thể ổn định hoặc không, như @pit:sosc-flat cho thấy.
:::

## Việc tính toán

Với $n = 2$ phương trình @eq:sosc-secular là một phương trình bậc hai. Với $n$ lớn hơn ta theo chứng minh: đưa về một ma trận đối xứng, và dùng phương pháp Jacobi của A1 (@alg:jacobi-eigen).

::: algorithm alg:sosc-normal-modes (Các dao động chuẩn)
1. đầu vào: các ma trận đối xứng cỡ $n \times n$ là $T_0$ và $U_0$, với $T_0$ xác định dương, và một sai số cho phép $\varepsilon > 0$
2. tính nhân tử Cholesky $C$ với $T_0 = CC^{\mathsf T}$; nếu thất bại, dừng: $T_0$ không xác định dương
3. giải $CB = U_0$ để tìm $B$, và giải $CA = B^{\mathsf T}$ để tìm $A$
4. tính các trị riêng $\lambda_1 \le \dots \le \lambda_n$ của $A$ và các vectơ riêng trực chuẩn $x_1, \dots, x_n$ bằng @alg:jacobi-eigen
5. với $k = 1, \dots, n$: giải $C^{\mathsf T}s_k = x_k$ để tìm $s_k$
6. với $k = 1, \dots, n$: nếu $\lambda_k > \varepsilon$, đặt $\nu_k = \sqrt{\lambda_k}$; nếu $\lvert\lambda_k\rvert \le \varepsilon$, báo một dao động không; nếu không, báo một nghiệm tăng
7. trả về $\lambda_k$, $s_k$ và các thông báo của bước 6
:::

Bước 3 cho ma trận @eq:sosc-reduced: $B = C^{-1}U_0$, và $B^{\mathsf T} = U_0C^{-\mathsf T}$ vì $U_0$ đối xứng. Mọi hệ đều là hệ tam giác. Gói `examples/C8/modes` có đoạn mã này cho các bước từ 2 đến 5, với các ma trận được lưu theo hàng.

```go file=examples/C8/modes/modes.go region=modes
c, err := Cholesky(t)
if err != nil {
    return nil, nil, err
}
a := zero(len(u))
for i, row := range u { // the rows of B^T, for C B = U
    a[i] = lower(c, row)
}
a = transpose(a)
for i, row := range a { // C A = B^T, and A is symmetric
    a[i] = lower(c, row)
}
lambda, s = Jacobi(a)
for k, x := range s {
    s[k] = upper(c, x)
}
```

Một nghiệm bằng không tính ra hiếm khi đúng bằng $0$. Nó có thể ra $-10^{-17}$, không có căn bậc hai thực. Vậy bước 6 cần sai số cho phép $\varepsilon$, một bội nhỏ của độ lớn của $A$.

::: check chk:sosc-normal-modes
1. Tìm các số $\lambda_1, \lambda_2$ và các hình dạng với $T_0 = I$ và $U_0 = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$.
2. Một hệ với $n = 2$ có $\lambda_1 = 0$ và $\lambda_2 = 4$. Viết mọi chuyển động của hệ tuyến tính hóa. Những chuyển động nào tuần hoàn?
3. Chứng tỏ rằng $s_j \cdot T_0s_k = 0$ suy ra từ $U_0s_j = \lambda_jT_0s_j$ và $U_0s_k = \lambda_kT_0s_k$ khi $\lambda_j \ne \lambda_k$.
:::
