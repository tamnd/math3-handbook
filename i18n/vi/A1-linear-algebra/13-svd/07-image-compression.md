---
title: Nén một bức ảnh
source: content/A1-linear-algebra/13-svd/07-image-compression.md
source_hash: "ce5f6888"
translator: agent
reviewed_by: ""
---

Một bức ảnh xám gồm $m \times n$ điểm ảnh là một ma trận cỡ $m \times n$ gồm các số từ 0 (đen) đến 255 (trắng). Mục này nén một bức ảnh như vậy bằng SVD và đo những gì định lý Eckart và Young hứa hẹn.

Bức ảnh thử nghiệm là một hình vẽ cỡ $128 \times 128$ gồm một ngôi nhà, một cái cây và mặt trời phía trên một cánh đồng có sọc. Nó được tạo bằng một công thức, để bạn có thể dựng lại mà không cần tải gì về. Các hàng chạy từ trên xuống dưới, và $i$ và $j$ đếm từ 0. Bầu trời tối dần xuống phía dưới, cánh đồng nhô lên thành một ngọn đồi thoai thoải, và mỗi quy tắc sau vẽ đè lên các quy tắc trước:

```go file=examples/A1/svd/svd_test.go region=pixel
v := 150 + 70*i/90 // sky
if (i-26)*(i-26)+(j-98)*(j-98) <= 13*13 {
    v = 250 // sun
}
if h := 88 - j*(127-j)/512; i >= h { // field
    v = 70 + (i-h)/2
    if (i/3)%2 == 0 {
        v += 18
    }
}
if 60 <= i && i < 100 && 14 <= j && j < 56 {
    v = 205 // wall
}
if 34 <= i && i < 60 && abs(2*j-69) <= 2*(i-34)+4 {
    v = 55 // roof
}
if 76 <= i && i < 100 && 28 <= j && j < 38 {
    v = 35 // door
}
if 68 <= i && i < 80 && 42 <= j && j < 51 {
    v = 120 // window
}
if 74 <= i && i < 104 && 98 <= j && j < 104 {
    v = 45 // trunk
}
if (i-62)*(i-62)+(j-101)*(j-101) <= 17*17 { // crown
    v = 75
    if (i*7+j*3)%5 == 0 {
        v += 30
    }
}
return float64(v)
```

Gói lưu bức ảnh trong tệp `testdata/picture.pgm`, ở định dạng PGM nhị phân. Một tệp PGM gồm một phần đầu ngắn dạng văn bản `P5`, chiều rộng, chiều cao và giá trị lớn nhất 255, theo sau là mỗi điểm ảnh một byte, lần lượt từng hàng. Các hàm `ReadPGM` và `WritePGM` của `compress.go` đọc và ghi tệp này, và nhiều trình xem ảnh hiển thị được nó.

Xấp xỉ hạng $k$ là tổng riêng $A_k$ của @thm:eckart-young. Nó chỉ cần $k$ cột đầu của $U$ và $V$ và $k$ giá trị kỳ dị đầu tiên:

```go file=examples/A1/svd/compress.go region=compress
m, n := len(u), len(v)
b := zeros(m, n)
for t := 0; t < k && t < len(sigma); t++ {
    for i := 0; i < m; i++ { // add σ_t u_t v_t^T, one row at a time
        c := sigma[t] * u[i][t]
        for j := 0; j < n; j++ {
            b[i][j] += c * v[j][t]
        }
    }
}
return b
```

Phép kiểm thử tính SVD của bức ảnh, các xấp xỉ với $k = 1, 5, 20, 50$ và sai số của chúng theo cả hai chuẩn. Nó cũng kiểm tra phần chuẩn phổ của @thm:eckart-young: chuẩn phổ của $A - A_k$, tính bằng một SVD thứ hai, phải bằng $\sigma_{k+1}$.

```go file=examples/A1/svd/svd_test.go region=picture
u, sigma, v, sweeps := SVD(a)
rank := 0
for _, s := range sigma {
    if s > 1e-10*sigma[0] {
        rank++
    }
}
total := 0.0 // the squared Frobenius norm of a
for _, s := range sigma {
    total += s * s
}
t.Logf("%d sweeps, rank %d, sigma1 = %.1f", sweeps, rank, sigma[0])
for _, k := range []int{1, 5, 20, 50} {
    b := Compress(u, sigma, v, k)
    e := zeros(128, 128) // the error a - b
    frob := 0.0
    for i := range a {
        for j := range a[i] {
            e[i][j] = a[i][j] - b[i][j]
            frob += e[i][j] * e[i][j]
        }
    }
    _, se, _, _ := SVD(e) // se[0] is the spectral norm of the error
    t.Logf("k = %2d: spectral %.4f, Frobenius %.4f, numbers stored %5d",
        k, se[0]/sigma[0], math.Sqrt(frob/total), k*(128+128+1))
    // Eckart-Young: the spectral error is sigma_{k+1}.
    if !near(se[0], sigma[k], 1e-9*sigma[0]) {
        t.Fatalf("k = %d: error %g, sigma_{k+1} = %g", k, se[0], sigma[k])
    }
}
```

Lần chạy mất 13 vòng quét và tìm ra hạng 66: bức ảnh có nhiều hàng và cột lặp lại, ở bầu trời và ở các sọc, nên hạng của nó nhỏ hơn hạng đầy đủ. Giá trị kỳ dị lớn nhất là $\sigma_1 = 18710.6$, gần với $\lVert A \rVert_F = 19429.1$, vì mảnh thứ nhất mang độ sáng trung bình: $\sigma_1^2$ chiếm 93% của $\lVert A \rVert_F^2$. Kết quả, với lượng lưu trữ của $A_k$ là $k(m + n + 1)$ số:

| $k$ | sai số phổ $\sigma_{k+1}/\sigma_1$ | sai số Frobenius | số lượng số lưu | tỉ lệ so với $128^2$ |
|---|---|---|---|---|
| 1 | 0.1628 | 0.2694 | 257 | 1.6% |
| 5 | 0.0534 | 0.1053 | 1285 | 7.8% |
| 20 | 0.0129 | 0.0421 | 5140 | 31.4% |
| 50 | 0.0034 | 0.0069 | 12850 | 78.4% |

@fig:compression-ranks cho thấy các bức ảnh. Với $k = 1$, chỉ còn lại mẫu độ sáng của các hàng và các cột, tức là một tích $\mathbf{u}_1\mathbf{v}_1^{\mathsf T}$ duy nhất. Với $k = 5$, ngôi nhà và mặt trời xuất hiện, kèm các sọc sai số dọc theo đường viền của chúng. Với $k = 20$, bức ảnh đã gần với bản gốc. Sai số còn lại nằm ở các đường viền tròn của mặt trời và cái cây, những chỗ mà một vài hàng và cột không mô tả tốt được. Mọi phần tử đều được cắt về khoảng từ 0 đến 255 trước khi vẽ, như @pit:low-rank-entries yêu cầu.

::: figure fig:compression-ranks {fig=a1-compression-ranks width=1.0}
Bức ảnh thử nghiệm (bên trái) và các xấp xỉ tốt nhất $A_k$ của nó với hạng $k = 1, 5, 20, 50$. Các sai số phổ tương đối là $0.163$, $0.053$, $0.013$ và $0.003$. Một bức ảnh hạng 20 lưu 5140 số thay vì 16384.
:::

Vì sao ảnh lại nén tốt? @fig:singular-value-decay so sánh các giá trị kỳ dị của bức ảnh với các giá trị kỳ dị của một ma trận cỡ $128 \times 128$ gồm các mức xám ngẫu nhiên. Các giá trị kỳ dị của bức ảnh giảm liên tục: $\sigma_{21}$ bằng 1.3% của $\sigma_1$, vì các hàng kề nhau của một bức ảnh giống nhau. Với nhiễu, $\sigma_2$ bằng khoảng 10% của $\sigma_1$, giá trị mang mức xám trung bình, và sau đó các giá trị giảm chậm: $\sigma_{51}$ vẫn bằng một nửa $\sigma_2$. Không có một tập nhỏ các mảnh nào mô tả được nhiễu, nên không có xấp xỉ hạng thấp nào tốt cho nó.

::: figure fig:singular-value-decay {fig=a1-singular-value-decay width=0.7}
Các giá trị kỳ dị $\sigma_k/\sigma_1$ trên thang lôgarit, với bức ảnh thử nghiệm và với một ma trận cỡ $128 \times 128$ gồm các giá trị ngẫu nhiên từ 0 đến 255, được ghi là nhiễu. Bức ảnh có hạng 66, nên đường cong của nó dừng ở đó. Nhiễu có hạng đầy đủ, và các giá trị của nó giảm chậm.
:::

::: remark rem:jpeg
Định dạng JPEG không dùng SVD. Nó cắt bức ảnh thành các khối $8 \times 8$ điểm ảnh và viết mỗi khối trong một cơ sở cố định gồm các hàm côsin, chủ đề của tập sách về giải tích Fourier. Một cơ sở cố định không cần lưu trữ, còn các vectơ $\mathbf{u}_i$ và $\mathbf{v}_i$ của SVD phải được lưu cùng bức ảnh. SVD cho cơ sở tốt nhất đối với một ma trận cụ thể; nó là công cụ được chọn khi dữ liệu không có cấu trúc cố định nào, như ở chương sau.
:::

Với các ma trận lớn, ngay cả một SVD cũng tốn kém, khoảng $mn^2$ phép toán. Các phương pháp ngẫu nhiên hóa tìm $k$ giá trị kỳ dị và vectơ kỳ dị đầu tiên với khoảng $mnk$ phép toán. Chúng nhân $A$ với một vài vectơ ngẫu nhiên, và các tích nằm chủ yếu trong bao tuyến tính của các vectơ kỳ dị trái đầu tiên [@halko2011]. @exr:svd-randomized thử điều này với hàm `Randomized` của gói.

::: check chk:svd-picture
1. Một bức ảnh cỡ $128 \times 128$ có hạng đầy đủ 128. $A_{10}$ lưu bao nhiêu số, và đó là bao nhiêu phần của bức ảnh?
2. Một bức ảnh có mọi hàng giống nhau. Hạng của nó bằng bao nhiêu, và $A_1$ tốt đến mức nào?
3. Vì sao $\sigma_1$ mang phần lớn $\lVert A \rVert_F$ với một bức ảnh có mọi mức xám nằm giữa 35 và 250?
:::
