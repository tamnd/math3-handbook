---
title: Một ví dụ và những giới hạn
source: content/A1-linear-algebra/14-data-pca/06-iris.md
source_hash: "12b88444"
translator: agent
reviewed_by: ""
---

Ronald Fisher in các số đo của Anderson thành một bảng trong một bài báo năm 1936 [@fisher1936], và từ đó bảng này trở thành một phép thử cho các phương pháp thống kê. Bảng liệt kê 50 bông hoa của mỗi loài *Iris setosa*, *Iris versicolor* và *Iris virginica*, với bốn độ dài tính bằng cm. Tệp `examples/A1/pca/testdata/iris.csv` chứa 150 hàng này. Các bản sao của dữ liệu trên internet khác bảng của Fisher ở một vài phần tử; tệp dùng ở đây theo đúng bảng của Fisher [@bezdek1999].

| đặc trưng | trung bình | độ lệch chuẩn |
| --- | --- | --- |
| chiều dài đài hoa | 5.843 | 0.828 |
| chiều rộng đài hoa | 3.057 | 0.436 |
| chiều dài cánh hoa | 3.758 | 1.765 |
| chiều rộng cánh hoa | 1.199 | 0.762 |

## Bốn thành phần chính

Chương trình Go sau đây, tức là hàm ví dụ của tệp kiểm thử, đọc tệp và in ra các hướng chính cùng phương sai và tỉ lệ của chúng:

```go file=examples/A1/pca/pca_test.go region=iris
f, err := os.Open("testdata/iris.csv")
if err != nil {
    panic(err)
}
defer f.Close()
_, x, _, err := ReadCSV(f)
if err != nil {
    panic(err)
}
r := PCA(x)
total := 0.0
for _, v := range r.Variances {
    total += v
}
for k, v := range r.Variances {
    fmt.Printf("w%d = (%6.3f %6.3f %6.3f %6.3f)  variance %.4f  share %4.1f%%\n", k+1,
        r.Directions[0][k], r.Directions[1][k], r.Directions[2][k], r.Directions[3][k],
        v, 100*v/total)
}
```

Chạy chương trình trong thư mục `examples/A1/pca` bằng lệnh `go test -run Example -v`. Nó in ra:

```text
w1 = ( 0.361 -0.085  0.857  0.358)  variance 4.2282  share 92.5%
w2 = ( 0.657  0.730 -0.173 -0.075)  variance 0.2427  share  5.3%
w3 = (-0.582  0.598  0.076  0.546)  variance 0.0782  share  1.7%
w4 = ( 0.315 -0.320 -0.480  0.754)  variance 0.0238  share  0.5%
```

Tổng các phương sai bằng $4.573$, vết của ma trận $S$ trong @eq:pca-iris-covariance. Hướng thứ nhất giải thích được 92.5% phương sai toàn phần, và hai hướng đầu tiên giải thích được 97.8%. Theo quy tắc mức cho trước, một hướng là đủ cho mức 90% và hai hướng là đủ cho mức 95%. Hình bên trái của @fig:scree-plot vẽ các tỉ lệ. Một hình vẽ như vậy là một [biểu đồ scree]{.idx}, đặt theo tên lớp đá vụn (scree) dưới chân vách núi: tỉ lệ đầu tiên là vách núi, và các tỉ lệ nhỏ sau nó là đá vụn.

::: figure fig:scree-plot {fig=a1-scree-plot width=0.95}
Tỉ lệ trong phương sai toàn phần của bốn hướng chính của dữ liệu hoa diên vĩ, vẽ bằng các cột, cùng tổng tích lũy vẽ bằng một đường. (a) Dữ liệu gốc tính bằng cm: 92.5%, 5.3%, 1.7%, 0.5%. (b) Dữ liệu đã chuẩn hóa: 73.0%, 22.9%, 3.7%, 0.5%.
:::

Hướng thứ nhất $\mathbf{w}_1 = (0.361, -0.085, 0.857, 0.358)$ có hệ số dương ở ba đặc trưng khác chiều rộng đài hoa, và hệ số lớn nhất ở chiều dài cánh hoa. Điểm thành phần chính của nó là một kiểu kích thước của bông hoa, chủ yếu do cánh hoa quyết định. Hướng thứ hai có các hệ số lớn nhất ở hai số đo của đài hoa. @fig:iris-pca vẽ hai điểm thành phần chính đầu tiên của mỗi bông hoa, $z_{i2}$ theo $z_{i1}$. Đây là mặt phẳng tốt nhất của @thm:best-subspace, nhìn thẳng từ phía trước, và nó giữ lại 97.8% phương sai.

::: figure fig:iris-pca {fig=a1-iris-pca width=0.85}
150 bông hoa trong mặt phẳng của hai hướng chính đầu tiên: điểm thành phần chính thứ nhất theo chiều ngang, điểm thành phần chính thứ hai theo chiều dọc. Các hình dạng đánh dấu loài: *setosa* (hình tròn đặc), *versicolor* (hình tròn rỗng) và *virginica* (dấu chéo). PCA không dùng đến loài; chỉ riêng điểm thành phần chính thứ nhất đã tách *setosa* ra.
:::

PCA không hề biết đến loài, nhưng hình vẽ tách được các loài một phần. Điểm thành phần chính thứ nhất của *setosa* nằm giữa $-3.22$ và $-2.20$, còn của hai loài kia đều lớn hơn $-0.91$. *Versicolor* có điểm thành phần chính thứ nhất từ $-0.91$ đến $1.56$ và *virginica* từ $0.52$ đến $3.80$, nên hai loài này chồng lên nhau. PCA tìm các hướng có phương sai lớn nhất, và các hướng này không nhất thiết là các hướng tách các nhóm tốt nhất. Trong cùng bài báo đó, Fisher dùng nhãn loài và tìm tổ hợp của bốn đặc trưng tách hai loài tốt nhất, đó là hàm phân biệt tuyến tính thứ nhất.

## Đơn vị đo

Cả bốn đặc trưng của hoa diên vĩ đều là độ dài tính bằng cm, nên dùng dữ liệu gốc là một lựa chọn hợp lý. Nhưng chiều dài cánh hoa chi phối hướng thứ nhất một phần vì phương sai của nó, $3.116$, là lớn nhất. Giả sử chiều rộng đài hoa được ghi bằng mm. Khi đó phương sai của nó tăng từ $0.190$ lên $19.0$, và hướng thứ nhất trở thành $(-0.037, 0.976, -0.202, -0.076)$, gần như chỉ còn chiều rộng đài hoa, với 84.6% phương sai. Những bông hoa không thay đổi; chỉ một đơn vị đo thay đổi.

Dữ liệu đã chuẩn hóa không có đơn vị. Ma trận hiệp phương sai của nó là ma trận các hệ số tương quan,
$$ R = \begin{bmatrix} 1 & -0.118 & 0.872 & 0.818 \\ -0.118 & 1 & -0.428 & -0.366 \\ 0.872 & -0.428 & 1 & 0.963 \\ 0.818 & -0.366 & 0.963 & 1 \end{bmatrix} , $$
với các trị riêng $2.918$, $0.914$, $0.147$ và $0.021$. Tổng của chúng bằng $4 = \operatorname{tr} R$. Hướng thứ nhất là $(0.521, -0.269, 0.580, 0.565)$, với các hệ số gần bằng nhau ở ba đặc trưng khác chiều rộng đài hoa, và nó giải thích được 73.0%. Hướng thứ hai là $(0.377, 0.923, 0.024, 0.067)$, gần như chỉ có chiều rộng đài hoa, và nó giải thích được 22.9%. Hình bên phải của @fig:scree-plot cho thấy các tỉ lệ. PCA trên dữ liệu gốc và PCA trên dữ liệu đã chuẩn hóa trả lời những câu hỏi khác nhau, và nói chung không cách nào là cách đúng. @exr:pca-standardized so sánh hai cách này cho hai đặc trưng.

## Những gì PCA không thấy được

PCA mô tả một đám điểm bằng trung bình và ma trận hiệp phương sai của nó, tức là bằng một ellipsoid. Những đám điểm mà ellipsoid mô tả kém sẽ cho kết quả gây hiểu lầm. @fig:pca-fails cho thấy ba loại.

::: figure fig:pca-fails {fig=a1-pca-fails width=0.98}
Ba đám điểm mà PCA gây hiểu lầm; các mũi tên là $2\sqrt{\lambda_1}\,\mathbf{w}_1$ và $2\sqrt{\lambda_2}\,\mathbf{w}_2$, vẽ từ trung bình. (a) Mười hai điểm trên một đường tròn: $S = \tfrac{6}{11}I$, và mọi hướng có cùng phương sai. (b) Mười chín điểm trên ba phần tư đường tròn: đường thẳng tốt nhất bỏ lỡ đường cong, trong khi chỉ một số (vị trí dọc theo đường cong) đã mô tả được nó. (c) Năm điểm cùng một điểm ở xa tại $(10, 0)$: hướng thứ nhất quay từ $45°$ sang $-31.5°$.
:::

- *Không có hướng ưu tiên.* Với các điểm phân bố đều trên một đường tròn, $S$ là một bội của $I$. Mọi vectơ đơn vị đều là vectơ riêng, nên các hướng chính không xác định, và một chương trình sẽ trả về một cặp vectơ vuông góc nào đó do sai số làm tròn chọn. Một thay đổi nhỏ trong dữ liệu có thể làm chúng quay một góc bất kỳ.
- *Cấu trúc cong.* Các điểm ở hình (b) nằm gần một đường cong, nên chỉ một số là đủ mô tả mỗi điểm. Nhưng không đường thẳng nào nằm gần đường cong: hướng thứ nhất chỉ giữ được 64% phương sai, và cần thêm cả hướng thứ hai. PCA chỉ tìm được cấu trúc phẳng.
- *Điểm ngoại lai.* Phương sai là một tổng bình phương, nên một điểm ở xa có trọng số lớn. Ở hình (c), điểm thứ sáu làm hướng thứ nhất của năm điểm quay một góc $76.5°$. Một điểm nằm xa các điểm khác đáng được xem xét trước khi chạy PCA: nó có thể là một lỗi trong dữ liệu.

::: check chk:pca-iris
1. Hai hướng cuối cùng giải thích được tổng cộng bao nhiêu phần trăm phương sai của dữ liệu hoa diên vĩ?
2. Vì sao tổng các trị riêng của dữ liệu hoa diên vĩ đã chuẩn hóa bằng 4?
3. Trong hình (a) của @fig:pca-fails, mười hai điểm là $(\cos 30k°, \sin 30k°)$ với $k = 0, \dots, 11$. Kiểm tra rằng $S = \tfrac{6}{11}I$.
:::
