---
title: "Thuật toán"
source: content/D4-probabilistic-method/10-discrepancy/07-dsc-algorithms.md
source_hash: "4f3b37ce"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:dsc-spencer xét cả $2^n$ phép tô màu, như @alg:dsc-partial-search làm với $n \le 20$. Vì vậy nó không cho thuật toán nhanh nào. Trong 25 năm, các thuật toán hiệu quả đã biết chỉ đạt được cỡ $\sqrt{n \ln n}$ của một phép tô màu ngẫu nhiên.

## Thuật toán của Bansal và thuật toán của Lovett và Meka

Bansal đưa ra một thuật toán ngẫu nhiên chạy trong thời gian đa thức và tìm được một phép tô màu có độ lệch $O(\sqrt{n})$ cho $n$ tập trên $n$ điểm [@bansal2010]. Thuật toán của ông di chuyển một vectơ trong $[-1, 1]^n$ theo các bước ngẫu nhiên nhỏ. Nó chọn phân phối của mỗi bước bằng cách giải một bài toán quy hoạch nửa xác định, và bổ đề tô màu một phần cho thấy bài toán đó có nghiệm. Lovett và Meka tìm ra một bước đi đơn giản hơn, không cần quy hoạch nửa xác định và cũng không cần định lý nào về sự tồn tại của các phép tô màu [@lovettmeka2015]. Bước chính của họ là một phép tô màu một phần với các phần tử thực.

::: proposition prop:dsc-lovett-meka (Lovett và Meka) {lean="none: a randomized algorithm with Gaussian walks; algorithms are not modeled"}
Cho $v_1, \dots, v_m$ là các vectơ trong $\mathbb{R}^n$, cho $x_0 \in [-1, 1]^n$, và cho $c_1, \dots, c_m \ge 0$ là các số với
$$ \sum_{i=1}^{m} \exp(-c_i^2/16) \le \frac{n}{16} . $$
Cho $\delta > 0$. Có một thuật toán ngẫu nhiên tìm được, với xác suất ít nhất $1/10$, một điểm $x \in [-1, 1]^n$ với $\lvert (x - x_0) \cdot v_i \rvert \le c_i \lVert v_i \rVert$ với mỗi $i$ và $\lvert x_j \rvert \ge 1 - \delta$ với ít nhất $n/2$ chỉ số $j$. Thời gian chạy của nó là đa thức theo $m$, $n$ và $1/\delta$.
:::

Ta phát biểu kết quả này mà không chứng minh [@lovettmeka2015, Theorem 4]. Với một hệ tập, cho $v_i$ là vectơ gồm các số không và một của $S_i$, để $\lVert v_i \rVert = \sqrt{\lvert S_i \rvert} \le \sqrt{n}$. Với $m = n$, điều kiện đúng khi mọi $c_i$ bằng $4 \sqrt{\ln 16} = 6.66$. Khi đó bước đầu tiên thay đổi mỗi tổng không quá $6.66 \sqrt{n}$, và nó đưa ít nhất một nửa số tọa độ đến gần $\pm 1$. Như trong chứng minh của @thm:dsc-spencer, ta lặp lại bước này trên các tọa độ còn lại, và cuối cùng ta làm tròn. Các số $c_i$ tăng chậm từ bước này sang bước khác, giống như $\lambda$ trong chứng minh của @thm:dsc-spencer, và các cận của các bước vẫn có tổng $O(\sqrt{n})$.

## Bước đi

Bước đi của Lovett và Meka diễn ra trong đa diện gồm các điểm $x \in [-1, 1]^n$ với $\lvert (x - x_0) \cdot v_i \rvert \le c_i \lVert v_i \rVert$ với mỗi $i$. Nó bắt đầu tại $x_0$ và đi các bước Gauss nhỏ. Khi một tọa độ đạt đến $\pm 1$, nó bị đóng băng. Khi ràng buộc của một tập đạt đến cận của nó, tập đó là chặt. Mỗi bước sau đó trực giao với các tọa độ đã đóng băng và với các tập chặt, nên bước đi ở lại trên các mặt mà nó đã đến. Vì bước đi di chuyển dọc theo các mặt của đa diện, nó được gọi là bước đi trên cạnh. Điều kiện trên các $c_i$ bảo đảm rằng chỉ có ít tập trở nên chặt, nên nhiều tọa độ đóng băng.

Chương trình chạy một dạng đơn giản của bước đi trên các hệ tập, với $x_0 = 0$ và một cận $b$ chung cho mọi tập. Một phép tô màu đầy đủ cần mọi tọa độ đóng băng. Vì vậy khi bước đi đến một đỉnh của đa diện trước lúc đó, chương trình nâng cận lên.

::: algorithm alg:dsc-walk (Một bước đi trên cạnh đơn giản)
1. đặt $x = 0$ và $b = \delta$, không có điểm nào đóng băng và không có tập nào chặt
2. nếu mọi điểm đều đóng băng, trả về phép tô màu $x$ và cận $b$
3. nếu các tọa độ đóng băng và các tập chặt sinh ra $\mathbb{R}^n$, đặt $b \leftarrow b + \delta$, và cho không tập nào là chặt
4. lấy một vectơ $u$ gồm các phần tử chuẩn tắc độc lập, chiếu nó lên không gian trực giao với các tọa độ đóng băng và các tập chặt, rồi nhân nó với $\gamma$
5. đặt $x \leftarrow x + \tau u$, với $\tau \le 1$ lớn nhất giữ $x$ trong $[-1, 1]^n$ và mọi $\lvert x(S_i) \rvert \le b$
6. đóng băng mỗi điểm với $x_j = \pm 1$, cho mỗi tập với $\lvert x(S_i) \rvert = b$ là chặt, và quay lại bước 2
:::

Cận $b$ chỉ tăng, và mọi bước giữ $\lvert x(S_i) \rvert \le b$ với mọi tập. Vậy phép tô màu mà bước đi trả về có độ lệch không quá cận cuối cùng. @fig:dsc-walk cho thấy một đường đi trong hình vuông.

::: figure fig:dsc-walk {fig=d4-dsc-walk width=1}
Bước đi của @alg:dsc-walk với $n = 2$ điểm và một tập duy nhất $S = \{1, 2\}$, với $\delta = 1/2$ và các bước cỡ $\gamma = 0.1$ (hạt giống 4). Bước đi bắt đầu tại 0 trong dải $\lvert x_1 + x_2 \rvert \le 1/2$, lang thang đến biên của dải, rồi di chuyển dọc theo biên đó đến cạnh $x_1 = 1$. Ở đó nó đứng tại một đỉnh, nên cận tăng lên 1, ứng với dải nhạt hơn. Sau đó nó đi xuống dọc theo cạnh đến góc $(1, -1)$. Đường đi có 92 bước và một lần nâng cận.
:::

Hàm `Walk` trong `examples/D4/discrepancy` giữ một cơ sở trực chuẩn của không gian sinh bởi các tọa độ đóng băng và các tập chặt. Nó thêm mỗi ràng buộc mới bằng bước Gram-Schmidt, làm hai lần để tăng độ chính xác, và nó coi một giá trị cách cận không quá $10^{-9}$ là nằm đúng trên cận. Một bước được viết như sau.

```go file=examples/D4/discrepancy/discrepancy.go region=walk
u := make([]float64, n)
for k := range u {
    u[k] = rng.NormFloat64()
}
for _, q := range basis {
    d := dot(q, u)
    for k := range u {
        u[k] -= d * q[k]
    }
}
tau := 1.0
for j := range u {
    u[j] *= gamma
    if !frozen[j] && u[j] != 0 {
        tau = min(tau, (math.Copysign(1, u[j])-x[j])/u[j])
    }
}
for i, set := range s.Sets {
    if d := sumF(set, u); !tight[i] && d != 0 {
        tau = min(tau, (math.Copysign(bound, d)-sumF(set, x))/d)
    }
}
for j := range x {
    x[j] += tau * u[j]
}
```

Bài kiểm thử chạy bước đi trên mười hệ ngẫu nhiên gồm 50 tập trên 50 điểm, với $\delta = \sqrt{50}$ và $\gamma = 0.1$. Nó kiểm tra rằng bước đi kết thúc tại một phép tô màu đầy đủ, rằng mọi tổng trên các tập không quá cận cuối cùng, và rằng cận này ít nhất bằng $\delta$. Ta không chứng minh cận nào cho số lần nâng $b$. @exr:dsc-compute-walk so sánh bước đi với các phép tô màu khác.

## Những gì chương này không đề cập

Độ lệch hình học hỏi $n$ điểm có thể nằm đều đến đâu trong hình vuông đơn vị xét theo mọi hình chữ nhật, hình tròn hoặc các hình khác; cuốn sách của Matoušek trình bày chủ đề này [@matousek1999]. Giả thuyết Komlós đòi hỏi các dấu $x_j$ sao cho $\sum_j x_j v_j$ có mọi phần tử bị chặn bởi một hằng số tuyệt đối, với mọi vectơ $v_j$ có độ dài không quá 1. Nó kéo theo giả thuyết Beck và Fiala, và nó còn mở. Định lý Banaszczyk cho cận $O(\sqrt{\log n})$ cho giả thuyết này [@banaszczyk1998].

::: check chk:dsc-algorithms
1. Kiểm tra rằng $n \exp(-c^2/16) \le n/16$ đúng với $c = 4 \sqrt{\ln 16}$, và tính $c$.
2. Trong @fig:dsc-walk, vì sao bước đi đứng tại một đỉnh khi nó đến cạnh $x_1 = 1$ trên biên của dải?
3. Vì sao mọi bước của @alg:dsc-walk giữ nguyên các tổng của các tập chặt?
:::
