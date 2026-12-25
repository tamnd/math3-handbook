---
title: "Các phương pháp tích phân symplectic"
source: content/C8-classical-mechanics/08-canonical-transformations/06-cano-integrators.md
source_hash: "11c5f4c4"
translator: agent
reviewed_by: ""
---

Dòng của một hệ Hamilton là một họ ánh xạ chính tắc. Một phương pháp tính thay dòng trong một thời gian ngắn $h$ bằng một ánh xạ đơn giản hơn. Bây giờ ta dựng những phương pháp mà mỗi bước là một ánh xạ chính tắc.

## Hai phương pháp

Ta xét các hàm tách được $H(q, p) = T(p) + U(q)$. Khi đó các phương trình Hamilton là $q' = \nabla T(p)$ và $p' = -\nabla U(q)$. Hai phần này là phép trôi và cú đẩy của @ex:cano-shears, và dòng của mỗi phần có một công thức đơn giản.

::: definition def:cano-symplectic-euler (Phương pháp Euler symplectic)
Một bước của **phương pháp Euler symplectic** với $h > 0$ là $(q, p) \mapsto (q_+, p_+)$ với
$$ p_+ = p - h\nabla U(q) , \qquad q_+ = q + h\nabla T(p_+) . $$ {#eq:cano-symplectic-euler}
:::

::: lean def:cano-symplectic-euler
:::

Khác biệt duy nhất so với phương pháp Euler (@alg:euler-method) là công thức thứ hai dùng động lượng mới. Có một phiên bản thứ hai, trước hết thay đổi $q$ rồi dùng vị trí mới trong cú đẩy. Trong chương này các con số thuộc về @eq:cano-symplectic-euler.

::: definition def:cano-stormer-verlet (Phương pháp Störmer-Verlet)
Một bước của **phương pháp Störmer-Verlet** với $h > 0$ là
$$ p_{1/2} = p - \frac{h}{2}\nabla U(q) , \qquad q_+ = q + h\nabla T(p_{1/2}) , \qquad p_+ = p_{1/2} - \frac{h}{2}\nabla U(q_+) . $$ {#eq:cano-verlet}
:::

::: lean def:cano-stormer-verlet
:::

Phương pháp này còn được gọi là phương pháp nhảy cóc (leapfrog). Một phương pháp một bước là một **phương pháp tích phân symplectic** nếu mỗi bước của nó cho một hệ Hamilton là một ánh xạ chính tắc, trên tập mở mà ở đó bước này xác định.

::: algorithm alg:cano-symplectic-euler (Một bước của phương pháp Euler symplectic)
1. đầu vào: $\nabla T$, $\nabla U$, một trạng thái $(q, p)$ và một bước $h > 0$
2. thay $p$ bằng $p - h\nabla U(q)$
3. thay $q$ bằng $q + h\nabla T(p)$
4. trả về $(q, p)$
:::

```go file=examples/C8/symplectic/symplectic.go region=euler
n := len(z) / 2
w := append([]float64(nil), z...)
q, p := w[:n], w[n:]
for i, g := range gradU(q) {
    p[i] -= h * g
}
for i, v := range gradT(p) {
    q[i] += h * v
}
return w
```

::: algorithm alg:cano-stormer-verlet (Một bước của phương pháp Störmer-Verlet)
1. đầu vào: $\nabla T$, $\nabla U$, một trạng thái $(q, p)$ và một bước $h > 0$
2. thay $p$ bằng $p - \frac{h}{2}\nabla U(q)$
3. thay $q$ bằng $q + h\nabla T(p)$
4. thay $p$ bằng $p - \frac{h}{2}\nabla U(q)$
5. trả về $(q, p)$
:::

```go file=examples/C8/symplectic/symplectic.go region=verlet
n := len(z) / 2
w := append([]float64(nil), z...)
q, p := w[:n], w[n:]
for i, g := range gradU(q) {
    p[i] -= h / 2 * g
}
for i, v := range gradT(p) {
    q[i] += h * v
}
for i, g := range gradU(q) {
    p[i] -= h / 2 * g
}
return w
```

Trong thuật toán cuối có hai gradient của $U$, nhưng gradient thứ hai là gradient thứ nhất của bước tiếp theo. Vậy một lần chạy dài chỉ cần một gradient mới cho mỗi bước.

::: proposition prop:cano-euler-canonical (Euler symplectic là chính tắc)
Cho $U$ trơn trên một tập mở $W \subseteq \mathbb{R}^n$ và $T$ trơn trên $\mathbb{R}^n$. Với mỗi $h$, ánh xạ @eq:cano-symplectic-euler là một vi phôi chính tắc từ $W \times \mathbb{R}^n$ lên một tập con mở của $\mathbb{R}^{2n}$.
:::

::: lean prop:cano-euler-canonical
:::

Bạn chứng minh điều này trong @exr:cano-euler-canonical.

::: proposition prop:cano-verlet-canonical (Störmer-Verlet là chính tắc)
Với $U$ và $T$ như trên, cho $S_h$ là bước @eq:cano-verlet trên tập mở gồm mọi $(q, p) \in W \times \mathbb{R}^n$ với $q_+ \in W$. Khi đó $S_h$ là một vi phôi chính tắc lên ảnh của nó, và nghịch đảo của nó là $S_{-h}$, tức là cùng công thức đó với $-h$ thay cho $h$.
:::

::: lean prop:cano-verlet-canonical
:::

Bạn chứng minh điều này trong @exr:cano-verlet-composition. Hãy so sánh với bước Euler hiện khi $n = 1$, $(q + hT'(p), p - hU'(q))$. Đạo hàm của nó có định thức $1 + h^2T''(p)U''(q)$. Với con lắc, đây là $1 + h^2\cos q$, không bằng $1$. Gần trạng thái nghỉ ổn định, mỗi bước làm các diện tích lớn lên.

## Con lắc trong một thời gian dài

::: example ex:cano-pendulum-energy (Bốn phương pháp với con lắc)
Cho $H = \frac12p^2 - \cos q$, với trạng thái đầu $q(0) = 1$, $p(0) = 0$. Bảng cho giá trị lớn nhất của $\lvert H(q_k, p_k) - H(q_0, p_0) \rvert$ trên các bước cho đến thời điểm $t$. RK4 là phương pháp Runge-Kutta cổ điển của @alg:foe-rk4.

| Phương pháp | $h$ | đến $t = 10$ | đến $t = 10^4$ |
| --- | --- | --- | --- |
| Euler hiện | $0.1$ | $0.540$ | hơn $100$ |
| Euler hiện | $0.2$ | $1.32$ | hơn $100$ |
| Euler symplectic | $0.1$ | $0.0226$ | $0.0226$ |
| Euler symplectic | $0.2$ | $0.0473$ | $0.0473$ |
| Störmer-Verlet | $0.1$ | $0.00106$ | $0.00106$ |
| Störmer-Verlet | $0.2$ | $0.00424$ | $0.00425$ |
| RK4 | $0.1$ | $5.27 \cdot 10^{-7}$ | $4.58 \cdot 10^{-4}$ |
| RK4 | $0.2$ | $1.54 \cdot 10^{-5}$ | $1.44 \cdot 10^{-2}$ |
:::

@fig:cano-energy-error cho thấy sự tăng của các sai số, và nó có ba bài học.

- Euler hiện nhận thêm năng lượng. Với $h = 0.2$, năng lượng tính được lớn hơn $1$ sau $t = 14.6$. Từ đó trở đi con lắc tính được đi qua điểm cao nhất, điều mà con lắc thật không bao giờ làm.
- RK4 lúc đầu là phương pháp chính xác nhất. Nhưng sai số năng lượng của nó tăng tỉ lệ với $t$. Với $h = 0.2$, ở cuối nó lớn hơn sai số của Störmer-Verlet.
- Với hai phương pháp symplectic, sai số tại $t = 10^4$ bằng sai số sau vài dao động đầu tiên. Với bước bằng một nửa, nó còn khoảng một nửa với Euler symplectic và khoảng một phần tư với Störmer-Verlet.

::: figure fig:cano-energy-error {fig=c8-cano-energy-error width=1.0}
Sai số năng lượng lớn nhất cho đến thời điểm $t$ với con lắc có $q(0) = 1$, $p(0) = 0$ và $h = 0.2$, trên các thang lôgarit. Sai số của RK4 tăng dọc theo một đường thẳng có độ dốc $1$. Sai số của hai phương pháp symplectic giữ nguyên mức cho đến $t = 10^4$.
:::

Việc sai số giữ nguyên mức cho đến $t = 10^4$ là một quan sát. Riêng tính chính tắc không chứng minh được điều này. @sec:cano-link-c1 nói những gì đã biết. Năng lượng tính được cũng không phải là hằng số: nó lên xuống trong mỗi dao động. “Symplectic” có nghĩa là $\omega$ được giữ nguyên, không phải $H$ được giữ nguyên.

@fig:cano-verlet-phase so sánh toàn bộ các quỹ đạo. Các điểm của Störmer-Verlet ở lại gần các đường cong đóng. Các điểm của Euler hiện đi ra ngoài và vượt qua đường phân lưu.

::: figure fig:cano-verlet-phase {fig=c8-cano-verlet-phase width=1.0}
Con lắc với $h = 0.2$. Đường cong nét đứt là đường phân lưu. (a) Störmer-Verlet, 200 bước từ $q = 0.5, 1, 1.5, 2, 2.5$ với $p = 0$. Các điểm ở lại gần các đường cong đóng. (b) Euler hiện, 100 bước từ $q = 1$, $p = 0$. Các điểm xoắn ốc ra ngoài, và con lắc tính được đi qua điểm cao nhất.
:::

## Một hành tinh qua một nghìn chu kỳ

::: example ex:cano-kepler-verlet (Quỹ đạo Kepler xuyên suốt)
Ta lấy quỹ đạo của @ex:nwtn-running-elements với $m = k = 1$, $\mathbf{q}(0) = (1, 0)$ và $\mathbf{p}(0) = (0, 1.2)$. Nó có $E = -0.28$, tâm sai $0.44$ và chu kỳ $14.9933$. Ta tính $1000$ chu kỳ bằng Störmer-Verlet.

| Số bước trong một chu kỳ | sai số năng lượng lớn nhất | góc quay của trục | khoảng cách sau $10$ chu kỳ | sau $1000$ chu kỳ |
| --- | --- | --- | --- | --- |
| $200$ | $4.45 \cdot 10^{-4}$ | $-3.09$ | $0.443$ | $1.59$ |
| $400$ | $1.11 \cdot 10^{-4}$ | $-0.774$ | $0.111$ | $3.20$ |

Sai số năng lượng đạt giá trị lớn nhất của nó trong chu kỳ đầu tiên và không tăng sau đó. Mômen động lượng không đổi, sai khác do làm tròn. Lý do rất đơn giản: một cú đẩy thay đổi $\mathbf{p}$ một bội của $\mathbf{q}$, và một phép trôi thay đổi $\mathbf{q}$ một bội của $\mathbf{p}$. Cả hai đều không thay đổi $\mathbf{q} \times \mathbf{p}$.
:::

Nhưng hành tinh tính được không ở chỗ của hành tinh thật. Trục của elip quay, trong ví dụ này là theo chiều kim đồng hồ, một góc cho trong bảng (tính bằng radian). Vectơ Runge-Lenz không được giữ nguyên. Vị trí trên quỹ đạo cũng sai: hai cột cuối cho khoảng cách Euclid giữa điểm tính được và điểm chính xác. Sau $1000$ chu kỳ, khoảng cách này có cỡ của quỹ đạo với cả hai bước. Vậy một phương pháp symplectic giữ được hình dạng của chuyển động trong một thời gian dài, nhưng nó không cho đúng vị trí. @fig:cano-kepler-verlet cho thấy cả hai điều.

::: figure fig:cano-kepler-verlet {fig=c8-cano-kepler-verlet width=1.0}
Quỹ đạo Kepler xuyên suốt tính bằng Störmer-Verlet với $200$ bước trong một chu kỳ. (a) Elip chính xác (nét đứt) và các chu kỳ tính được thứ $1$, $250$ và $500$. Trục quay theo chiều kim đồng hồ. (b) Sai số năng lượng lớn nhất trong mỗi chu kỳ, với $1000$ chu kỳ. Nó ở dưới $4.5 \cdot 10^{-4}$.
:::

::: pitfall pit:cano-variable-step (Thay đổi bước)
Ta dễ muốn dùng một bước nhỏ gần tâm và một bước lớn ở xa. Nếu $h$ phụ thuộc vào trạng thái, thì một bước là $z \mapsto S_{h(z)}(z)$. Ánh xạ này nói chung không chính tắc, và tính chất tốt trong thời gian dài có thể mất. Vì lý do này, @alg:cano-stormer-verlet có $h$ cố định.
:::

::: check chk:cano-integrators
1. Viết một bước của phương pháp Euler symplectic cho $H = \frac12(q^2 + p^2)$ dưới dạng một ma trận, và kiểm tra định thức của nó.
2. Chứng tỏ rằng bước này giữ nguyên chính xác hàm $p^2 - hqp + q^2$.
3. Với $h > 0$ nào thì các đường mức của hàm này là các elip? Điều gì có thể xảy ra với các điểm khi $h$ lớn hơn?
:::
