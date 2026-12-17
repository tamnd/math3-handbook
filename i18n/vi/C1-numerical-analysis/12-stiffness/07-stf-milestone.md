---
title: "Cột mốc"
source: content/C1-numerical-analysis/12-stiffness/07-stf-milestone.md
source_hash: "de121806"
translator: agent
reviewed_by: ""
---

Chương 11 và chương này dựa trên hai định lý của Dahlquist. Chúng nhìn một phương pháp đa bước tuyến tính từ hai phía. Định lý thứ nhất cho $h \to 0$ trên một bài toán cố định. Định lý thứ hai cố định $h$ và cho bài toán cứng tùy ý.

| | Định lý tương đương và rào cản thứ nhất | Rào cản thứ hai |
| --- | --- | --- |
| Câu hỏi | Các giá trị có hội tụ khi $h \to 0$ không? | Các giá trị có bị chặn với mọi $h$ trên các bài toán tuyến tính cứng không? |
| Điều kiện | tính ổn định không: các nghiệm của $\rho$ (@def:lmm-zero-stable) | tính A-ổn định: các nghiệm của $\rho - z \sigma$ với mọi $\operatorname{Re} z \le 0$ (@def:stf-a-stable) |
| Kết quả | nhất quán và có tính ổn định không tương đương với hội tụ (@thm:lmm-equivalence) | một chặn với mọi bước, không có giới hạn từ $\lambda$ |
| Điều bị cấm | bậc trên $k + 2$ với $k$ chẵn, $k + 1$ với $k$ lẻ, $k$ với các phương pháp hiện (@thm:lmm-first-barrier) | bậc trên 2, và $C > -\frac{1}{12}$ ở bậc 2 (@thm:stf-second-barrier) |
| Điều được phép | các phương pháp Adams với mọi bậc, BDF đến $k = 6$ | phương pháp hình thang và BDF2 |

Định lý thứ nhất nói về mọi bài toán, và rào cản của nó vẫn để lại các bậc cao. Định lý thứ hai nói về lớp các bài toán cứng, và rào cản của nó rất nặng: một phương pháp đa bước A-ổn định không chính xác hơn phương pháp hình thang. Cả hai chứng minh đều biến một tính chất của phương pháp thành một khẳng định về vị trí các nghiệm của một đa thức, rồi dùng giải tích phức trên các nghiệm này.

## Sống chung với rào cản

Trong thực hành, các bộ giải cho bài toán cứng dùng ba cách để đi vòng qua rào cản thứ hai.

1. *Tính ổn định yếu hơn.* Các phương pháp BDF bậc 3 đến 6 là A($\alpha$)-ổn định với các góc của @fig:stf-bdf-regions. Nhiều bài toán cứng có các trị riêng lớn gần trục thực âm, và với chúng một hình quạt là đủ. Các chương trình BDF bắt đầu từ C. W. Gear [@gear1971] thay đổi bậc và bước, và chúng giải một hệ cỡ $n$ với ma trận $I - h \beta_k J$ trong mỗi lần lặp Newton. Điều này làm một bước rẻ. Các giới hạn là bậc, nhiều nhất 5 hoặc 6, và các trị riêng gần trục ảo, vốn nằm ngoài hình quạt.
2. *Các phương pháp một bước.* Các phương pháp Runge-Kutta ẩn không phải là phương pháp đa bước tuyến tính, và rào cản không áp dụng cho chúng. Radau IIA ba nấc có bậc 5 và L-ổn định. Mỗi bước giải một hệ lớn hơn, nhưng các bước có thể dài, và phương pháp làm tắt dần hoàn toàn các thành phần nhanh. Nó phù hợp với độ chính xác cao và với các bài toán có trị riêng gần trục ảo.
3. *Bậc thấp.* Với độ chính xác vừa phải, phương pháp hình thang và BDF2 thường là đủ, và chúng dễ cài đặt và dễ phân tích.

Chương trình BDF2 với bước thay đổi cho thấy công việc của một chương trình đa bước. Với tỉ số bước $w = h_n/h_{n - 1}$, phương pháp nội suy $y_{n - 1}$, $y_n$ và $y_{n + 1}$ bằng một đa thức bậc hai, và đòi đạo hàm của nó tại $t_{n + 1}$ bằng $f(t_{n + 1}, y_{n + 1})$. Mỗi bước giải $z = g + c f(t_{n + 1}, z)$ tìm $z = y_{n + 1}$ bằng phương pháp Newton, với giá trị đầu từ phép ngoại suy tuyến tính.

```go file=examples/C1/stiff/stiff.go region=bdf-variable
// solve z = g + c f(t, z) by Newton's method from the given z
for it := 0; it < 10; it++ {
    fz := f(t, z)
    res.Evals++
    r := make([]float64, n)
    for i := range r {
        r[i] = -(z[i] - g[i] - c*fz[i])
    }
    J := jac(t, z)
    M := make([][]float64, n) // I - c J
    for i := range M {
        M[i] = make([]float64, n)
        for j := range M[i] {
            M[i][j] = -c * J[i][j]
        }
        M[i][i]++
    }
    d := solve(M, r)
    small := true
    for i := range z {
        z[i] += d[i]
        if math.Abs(d[i]) > 1e-12*(1+ode.Norm(z)) {
            small = false
        }
    }
    if small {
        return z, true
    }
}
```

Ba bộ giải của tập sách so sánh như sau trên bài toán Robertson @eq:stf-robertson trên $[0, 40]$ với dung sai tương đối $10^{-6}$. Bảng cho số bước được chấp nhận, số lần tính $f$, số bước bị loại, và sai số tương đối lớn nhất của một thành phần tại $t = 40$ so với một nghiệm tham chiếu.

| Bộ giải | Số bước | Số lần tính $f$ | Bị loại | Sai số tương đối |
| --- | --- | --- | --- | --- |
| Radau IIA, 3 nấc | 23 | 1026 | 0 | $7.2 \cdot 10^{-8}$ |
| BDF2 | 393 | 987 | 3 | $5.6 \cdot 10^{-5}$ |
| Dormand-Prince | 36140 | 296305 | 13244 | $2.1 \cdot 10^{-2}$ |

Cặp hiện làm khối lượng công việc gấp ba trăm lần các bộ giải ẩn và cho kết quả tệ nhất. Phép kiểm tra sai số của nó là tương đối so với $1 + \lvert y_i \rvert$, nên nó không phân giải được $y_2$ nhỏ, và hơn một phần tư số bước của nó bị loại tại giới hạn ổn định. Hai bộ giải ẩn dùng số lần tính $f$ gần như nhau. Radau IIA dùng chúng trong các lần lặp Newton trên ít bước dài, còn BDF2 dùng chúng trong nhiều bước rẻ với bậc thấp hơn. Các con số không tính các ma trận Jacobi và các phân tích LU, vốn chiếm phần lớn chi phí khi $n$ lớn, và khi đó các hệ rẻ hơn của các chương trình BDF có lợi.

## Những gì tập sách đã xây dựng

Chương cuối dùng phần lớn các công cụ của tập sách. Nó lấy làm tròn và tính điều kiện từ Chương 1, và phương pháp Newton cho các phương trình nấc từ Chương 2. Các phương pháp collocation dựa trên nội suy và cầu phương từ Chương 3 và 6, các ma trận Newton dựa trên phép khử Gauss từ Chương 7, và tính cứng của một hệ dựa trên các trị riêng của Chương 9. Bản thân các phương pháp đến từ Chương 10 và 11. Khuôn mẫu của tập sách lặp lại ở đây: một phương pháp được suy ra từ một phép xấp xỉ, sai số của nó được chứng minh, tính ổn định của nó được phân tích, và một chương trình kiểm tra cả hai.

::: check chk:stf-milestone
1. Phương pháp nào trong các phương pháp sau bị rào cản thứ hai loại trừ: một phương pháp 3 bước A-ổn định bậc 3, một phương pháp 3 bước A($80°$)-ổn định bậc 3, một phương pháp Runge-Kutta ẩn A-ổn định bậc 6?
2. Vì sao BDF2 cần ít lần tính $f$ cho mỗi bước hơn Radau IIA, và vì sao nó cần nhiều bước hơn?
3. Nêu hai lý do vì sao cặp hiện trong bảng loại nhiều bước như vậy.
:::
