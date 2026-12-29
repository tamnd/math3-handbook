---
title: "Phép tự sửa và một danh sách ngắn"
source: content/D9-boolean-functions/05-testing-and-learning/03-tlrn-correction.md
source_hash: "caff33b5"
translator: agent
reviewed_by: ""
---

Giả sử phép thử BLR chấp nhận $f$ với xác suất $0.95$. Theo @thm:tlrn-blr, $f$ trùng với một hàm chẵn lẻ $\chi_S$ nào đó trên ít nhất $95$ % số điểm. Ta không biết $S$, và ta không biết $5$ % lỗi nằm ở đâu. Mục này chỉ ra hai điều. Thứ nhất, ta có thể tính $\chi_S(x)$ tại một điểm $x$ bất kỳ bằng một vài câu hỏi tới $f$, kể cả tại một điểm mà $f$ sai. Phương pháp này gọi là **phép tự sửa**. Thứ hai, chỉ có ít hàm chẵn lẻ có thể gần $f$.

## Các phiếu

Cho $f$ là $\delta$-gần $\chi_S$, và cho $E = \{x : f(x) \ne \chi_S(x)\}$ là tập các lỗi, nên $\lvert E \rvert \le \delta 2^n$. Để đoán $\chi_S(x)$, chọn $y$ theo phân phối đều và đưa ra $f(y) f(xy)$. Ta gọi kết quả này là một *phiếu*. Nếu cả $y$ lẫn $xy$ đều không nằm trong $E$, thì phiếu là $\chi_S(y) \chi_S(xy) = \chi_S(x) \chi_S(y)^2 = \chi_S(x)$.

::: proposition prop:tlrn-self-correction (Phép tự sửa) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ là $\delta$-gần $\chi_S$, và cho $x \in \{-1, 1\}^n$.

1. Một phiếu, với $y$ có phân phối đều, bằng $\chi_S(x)$ với xác suất ít nhất là $1 - 2\delta$.
2. Cho $0 \le \delta < \frac{1}{4}$ và $k \ge 1$. Lấy $k$ phiếu với $y_1, \dots, y_k$ độc lập và có phân phối đều, và đưa ra giá trị mà hơn một nửa số phiếu cho, hoặc $1$ khi hòa phiếu. Kết quả khác $\chi_S(x)$ với xác suất nhiều nhất là $\exp(-2k(\frac{1}{2} - 2\delta)^2)$.
:::

::: proof
Phần 1. Viết $xE = \{xe : e \in E\}$. Phiếu chỉ sai khi đúng một trong hai điểm $y$ và $xy$ nằm trong $E$, vì hai lỗi triệt tiêu nhau. Điểm $xy$ nằm trong $E$ khi và chỉ khi $y \in xE$, vì $x x = (1, \dots, 1)$. Vậy phiếu sai khi và chỉ khi $y$ nằm trong hiệu đối xứng $E \mathbin{\triangle} xE$, và

$$ \Pr_y[\text{phiếu sai}] = \frac{\lvert E \mathbin{\triangle} xE \rvert}{2^n} \le \frac{\lvert E \rvert + \lvert xE \rvert}{2^n} \le 2\delta . $$

Phần 2. Đặt $Z_j = 1$ khi phiếu thứ $j$ sai và $Z_j = 0$ trong trường hợp còn lại. Các $Z_j$ là độc lập, có giá trị trong $[0, 1]$, và mỗi biến có trung bình $p \le 2\delta < \frac{1}{2}$. Kết quả chỉ có thể sai khi ít nhất một nửa số phiếu sai, tức là $\sum_j Z_j \ge \frac{k}{2}$. Với $s = k(\frac{1}{2} - p) > 0$, biến cố này là $\sum_j (Z_j - p) \ge s$. Cận một phía của Hoeffding (@thm:hoeffding) cho xác suất nhiều nhất là $\exp(-2s^2/k) = \exp(-2k(\frac{1}{2} - p)^2)$. Số này nhiều nhất là $\exp(-2k(\frac{1}{2} - 2\delta)^2)$, vì $\frac{1}{2} - p \ge \frac{1}{2} - 2\delta > 0$.
:::

Cận trong phần 1 không phụ thuộc vào $x$. Đây là điểm mấu chốt của phương pháp: cận cũng đúng tại $x \in E$. Cận $1 - 2\delta$ là cận chặt khi $E$ và $xE$ không giao nhau. Khi $x$ là điểm đơn vị $(1, \dots, 1)$, hai tập bằng nhau, và phiếu $f(y)^2 = 1$ luôn đúng.

Với $\delta = \frac{1}{8}$, ta có $\frac{1}{2} - 2\delta = \frac{1}{4}$, và cận là $\exp(-k/8)$. Vậy $k \ge 8 \ln(1/\eta)$ phiếu cho xác suất thất bại nhiều nhất là $\eta$. Với $\eta = 0.01$, điều kiện này là $k \ge 36.84$, nên cần $37$ phiếu, tức là $74$ câu hỏi. Với $\delta \ge \frac{1}{4}$, phương pháp không cho kết luận nào: khi đó $2\delta \ge \frac{1}{2}$, và một phiếu có thể sai một nửa số lần.

```go file=examples/D9/learn/learn.go region=correction
var good int64
for y := range v {
    if v[y]*v[x^y] == walsh.Chi(s, x) {
        good++
    }
}
```

::: example ex:tlrn-correction (Các phiếu tại các lỗi)
Lấy $n = 5$ và $f = \chi_{\{1, 2\}}$ với dấu bị đổi tại bốn điểm. Tại các điểm này, các tọa độ bằng $-1$ tạo thành các tập $\emptyset$, $\{1, 2, 3\}$, $\{3, 4\}$ và $\{1, 4, 5\}$. Khi đó $\delta = \frac{4}{32} = \frac{1}{8}$, và $\hat{f}(\{1, 2\}) = 1 - \frac{2}{8} = \frac{3}{4}$ theo @prop:tlrn-distance. Chương trình tính xác suất chính xác để một phiếu đúng tại mỗi $x$. Tại điểm đơn vị, điểm đầu tiên trong bốn điểm, xác suất này là $1$. Tại mỗi điểm lỗi trong ba điểm còn lại, nó là $\frac{7}{8}$. Giá trị nhỏ nhất trên cả $32$ điểm là $\frac{3}{4} = 1 - 2\delta$, đúng như phần 1 cho phép.
:::

Điều kiện $\delta < \frac{1}{4}$ cũng bảo đảm rằng hàm chẵn lẻ gần nhất là duy nhất. Nếu $f$ là $\delta$-gần cả $\chi_S$ lẫn $\chi_T$ với $S \ne T$, thì bất đẳng thức tam giác sẽ cho $\operatorname{dist}(\chi_S, \chi_T) \le 2\delta < \frac{1}{2}$. Nhưng hai hàm chẵn lẻ khác nhau thì khác nhau tại đúng một nửa số điểm (@exr:tlrn-two-parities). Vậy hàm đích $\chi_S$ của các phiếu được xác định duy nhất.

## Ít hệ số lớn

Chứng minh cho phép thử BLR tìm ra một hệ số lớn. Với một hàm xa tất cả các hàm chẵn lẻ, có thể có vài hệ số cỡ vừa. Đẳng thức Parseval giới hạn số lượng của chúng.

::: proposition prop:tlrn-large-coefficients (Ít hệ số lớn) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \mathbb{R}$ với $\mathbb{E}[f^2] \le 1$, và cho $\theta > 0$. Có nhiều nhất là $1/\theta^2$ tập $S$ có $\lvert \hat{f}(S) \rvert \ge \theta$. Với $f$ là hàm Boole và $0 \le \delta < \frac{1}{2}$, có nhiều nhất là $1/(1 - 2\delta)^2$ hàm $\pm \chi_S$ là $\delta$-gần $f$.
:::

::: proof
Cho $L$ là tập các $S$ có $\lvert \hat{f}(S) \rvert \ge \theta$. Theo đẳng thức Parseval (@thm:wcub-parseval),

$$ \lvert L \rvert \theta^2 \le \sum_{S \in L} \hat{f}(S)^2 \le \sum_{S} \hat{f}(S)^2 = \mathbb{E}[f^2] \le 1 . $$

Với khẳng định thứ hai, @prop:tlrn-distance và nhận xét sau nó nói rằng $\pm \chi_S$ là $\delta$-gần $f$ khi và chỉ khi $\pm \hat{f}(S) \ge 1 - 2\delta$. Khi đó $\lvert \hat{f}(S) \rvert \ge \theta$ với $\theta = 1 - 2\delta > 0$. Với mỗi $S$, nhiều nhất một dấu thỏa điều kiện: nếu $\hat{f}(S) \ge \theta$ và $-\hat{f}(S) \ge \theta$, thì cộng lại ta được $0 \ge 2\theta$, điều này sai. Áp dụng khẳng định thứ nhất.
:::

Cận này là cận chặt. Hàm bent $\mathrm{IP}_{2k}$ của @prop:wcub-bent có $\lvert \hat{f}(S) \rvert = 2^{-k}$ với cả $4^k$ tập $S$. Với $\theta = 2^{-k}$, cả $4^k = 1/\theta^2$ tập đều có $\lvert \hat{f}(S) \rvert \ge \theta$. Với $\mathrm{IP}_6$, chương trình tìm ra $64$ hệ số, mỗi hệ số bằng $\pm \frac{1}{8}$.

Mệnh đề nói rằng danh sách các hàm chẵn lẻ gần $f$ là ngắn. Nó không nói cách tìm danh sách đó. Tính chính xác cả $2^n$ hệ số cần toàn bộ bảng, tức là $2^n$ câu hỏi. @sec:tlrn-goldreich-levin tìm danh sách bằng một số câu hỏi là đa thức theo $n$ và $1/\theta$.

::: check chk:tlrn-correction

1. Cho $f$ là $0.1$-gần $\chi_S$. Hãy nêu một cận dưới cho xác suất để một phiếu tại $x$ là đúng.
2. Vì sao phương pháp thất bại với $\delta = \frac{1}{4}$?
3. Một hàm thực $f$ có $\mathbb{E}[f^2] = 1$. Có thể có bao nhiêu hệ số có giá trị tuyệt đối ít nhất là $0.3$?
:::
