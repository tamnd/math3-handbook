---
title: "Khi nào nên chọn số phức"
source: content/G24-olympiad-geometry/08-complex-coordinates/05-cxg-choice.md
source_hash: "0786f673"
translator: agent
reviewed_by: ""
---

Số phức biến một hình vẽ thành đại số, và các phép tính đại số có thể dài ra rất nhanh. Mục này cho biết khi nào phương pháp có lợi, và cách viết một lời giải mà người đọc có thể kiểm tra.

## Những dấu hiệu cho thấy phương pháp phù hợp

- Nhiều điểm nằm trên một đường tròn. Hãy lấy nó làm đường tròn đơn vị. Khi đó $\overline{a} = 1/a$, và dây cung, tiếp tuyến, chân đường vuông góc và trực tâm có công thức ngắn (@sec:cxg-unit-circle).
- Hình vẽ có các phép quay theo những góc cố định: tam giác đều, hình vuông, đa giác đều. Một phép quay là phép nhân với $\omega$, với $i$ hoặc với một căn khác của đơn vị (@sec:cxg-similar).
- Bài toán yêu cầu chứng minh một góc vuông, các đường thẳng song song, hoặc các điểm cùng nằm trên một đường tròn. Khi đó bước cuối là một phép kiểm tra trong @prop:cxg-lines hoặc @thm:cxg-concyclic.

## Những dấu hiệu cho thấy phương pháp không phù hợp

- Hình vẽ có từ hai đường tròn trở lên ở vị trí tổng quát. Chỉ một trong số đó có thể là đường tròn đơn vị.
- Giả thiết là các tỉ số của các góc, như trong bài IMO 2020/1 (@sec:cxg-olympiad). Góc $2x$ ứng với bình phương của $e^{ix}$, và góc $3x$ ứng với lập phương của nó, nên các công thức cần đến căn.
- Hình vẽ có một đường phân giác, một đường tròn nội tiếp hoặc một đường tròn bàng tiếp. Khi đó ta cần các căn bậc hai của @lem:cxg-square-roots, và phải cẩn thận khi chọn dấu.
- Điều phải chứng minh nói về tổng của các độ dài. Một tổng các môđun không rút gọn được.

Trong những trường hợp này, các phép biến đổi góc, phương tích của một điểm hoặc các phép biến hình của Chương 6 thường ngắn hơn.

## Cách viết một lời giải

Một lời giải bằng tọa độ cũng là một chứng minh như mọi chứng minh khác, nên nó phải nêu lý do. Hãy theo năm bước sau.

1. Nói rõ cách đặt hình vẽ vào mặt phẳng: đường tròn nào là đường tròn đơn vị, hoặc điểm nào là 0.
2. Nêu tên các điểm tự do và các điều kiện của chúng: nằm trên đường tròn đơn vị, khác nhau, và chạy theo chiều nào.
3. Cho mỗi điểm còn lại bằng một công thức, cùng với kết quả dẫn đến công thức đó.
4. Với mỗi phân số, nói rõ vì sao mẫu số khác 0. Thường thì lý do là hai điểm nào đó khác nhau.
5. Kết thúc bằng một phép kiểm tra, và nói rõ kết quả nào biến phép kiểm tra đó thành điều phải chứng minh. Hãy xem xét các trường hợp mà phép kiểm tra bỏ sót.

::: example ex:cxg-reflect-midpoint (Ảnh đối xứng của trực tâm qua một trung điểm)
Cho tam giác $ABC$ có tâm đường tròn ngoại tiếp $O$ và trực tâm $H$, và gọi $M$ là trung điểm của $BC$. Chỉ ra rằng ảnh đối xứng của $H$ qua $M$ là điểm xuyên tâm đối của $A$ trên đường tròn ngoại tiếp.

*Từ hình vẽ đến ý tưởng.* Chương 2 chứng minh điều này bằng góc (@thm:cyq-reflect-orthocentre (b)). Ở đây các đỉnh nằm trên một đường tròn, và $h = a + b + c$, nên phương pháp phù hợp.

::: proof
Lấy đường tròn ngoại tiếp làm đường tròn đơn vị, nên $o = 0$. Các điểm tự do là $a$, $b$, $c$ trên đường tròn đơn vị, đôi một khác nhau. Theo @prop:cxg-orthocentre, $h = a + b + c$, và $m = (b + c)/2$ theo bảng của @sec:cxg-dictionary. Ảnh đối xứng của $H$ qua $M$ là điểm $h'$ sao cho $m$ là trung điểm của $H$ và $H'$, nên $h' = 2m - h = -a$. Điểm $-a$ nằm trên đường tròn đơn vị, và $O = 0$ là trung điểm của đoạn thẳng nối $A$ với điểm này, nên điểm này là điểm xuyên tâm đối của $A$. Không mẫu số nào chứa chữ, nên không trường hợp nào bị bỏ sót.
:::
:::

## Kiểm tra một phỏng đoán bằng số

Trước khi chứng minh một khẳng định, bạn có thể thử nó trên các hình vẽ ngẫu nhiên. Trong chương trình `examples/G24/cxgeo`, một khẳng định về một tam giác trên đường tròn đơn vị là một hàm trả về 0 khi khẳng định đúng. Đoạn chương trình dưới đây thử hàm đó trên các tam giác ngẫu nhiên và trả về môđun lớn nhất mà nó tìm được.

```go file=examples/G24/cxgeo/cxgeo.go region=guess
// Guess is a statement about a triangle abc on the unit circle. It returns
// a number that is 0 when the statement holds for this triangle.
type Guess func(a, b, c complex128) complex128

// Worst tries the guess on n random triangles on the unit circle, with a
// fixed seed. It returns the largest modulus of the result. A small value
// is evidence, not a proof.
func Worst(g Guess, n int, seed uint64) float64 {
    r := rand.New(rand.NewPCG(seed, 8))
    on := func() complex128 { return cmplx.Rect(1, 2*math.Pi*r.Float64()) }
    worst := 0.0
    for k := 0; k < n; k++ {
        worst = math.Max(worst, cmplx.Abs(g(on(), on(), on())))
    }
    return worst
}
```

Tệp kiểm thử `cxgeo_test.go` thử hai phỏng đoán trên 10,000 tam giác. Phỏng đoán thứ nhất nói rằng ảnh đối xứng của $H$ qua $BC$ nằm trên đường tròn ngoại tiếp, và giá trị lớn nhất mà hàm trả về là khoảng $1.3 \cdot 10^{-15}$. Phỏng đoán thứ hai nói rằng $O$, tâm đường tròn nội tiếp $I$ và $H$ thẳng hàng, và giá trị lớn nhất của nó gần bằng 1. Vậy phỏng đoán thứ hai sai, và một trong các tam giác ngẫu nhiên là một phản ví dụ. Phỏng đoán thứ nhất vẫn chỉ có khả năng cao là đúng. Một giá trị nhỏ ủng hộ phỏng đoán nhưng không phải là một chứng minh, vì việc làm tròn che đi các sai số nhỏ và 10,000 tam giác không phải là mọi tam giác. Chứng minh nằm ở @exr:cxg-reflect-orthocentre.

::: check chk:cxg-choice
1. Với mỗi bài toán, hãy cho biết số phức có phù hợp không, và vì sao. (a) Các hình vuông được dựng trên các cạnh của một hình bình hành. (b) Hai đường tròn cắt nhau tại $P$ và $Q$, và một đường thẳng đi qua $P$ cắt lại chúng. (c) Trong một tam giác, $\angle A = 2\angle B$.
2. Viết một `Guess` bằng 0 khi chân đường cao kẻ từ $A$ nằm trên đường tròn chín điểm. Dùng hàm `Foot(a, b, z)` của gói `cxgeo`, hàm này trả về chân đường vuông góc kẻ từ $z$ đến đường thẳng $ab$.
3. Khi thử một phỏng đoán, hàm trả về giá trị lớn nhất là $3 \cdot 10^{-16}$ trên $10^6$ tam giác. Khẳng định đã được chứng minh chưa?
:::
