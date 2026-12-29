---
title: Các con số làm bằng chứng
source: content/F12-history-of-mathematics/01-sources-and-methods/07-srcm-recompute.md
source_hash: "4d882296"
translator: agent
reviewed_by: ""
---

Một nguồn toán học có một ưu thế so với phần lớn các nguồn khác: bạn có thể kiểm tra nó. Mỗi con số của một bảng đã được làm ra theo một quy tắc nào đó. Nếu bạn tìm ra quy tắc, bạn có thể làm lại từng con số, và mỗi chỗ khác biệt là một lỗi của nguồn.

Chúng tôi xếp các lỗi của một nguồn thành ba loại.

1. Một *lỗi chép* đặt một con số đúng vào một dạng sai khi người chép chuyển nó từ chỗ này sang chỗ khác. Hai vị trí bị viết dính vào nhau, một vị trí bị rơi mất, hoặc một ký hiệu bị đọc thành một ký hiệu giống nó.
2. Một *lỗi tính* là một kết quả sai của một phép toán, chẳng hạn một tổng ở chỗ của hai vị trí riêng biệt.
3. Một *lỗi phương pháp* đưa vào một con số mà phương pháp tạo ra ở một bước khác. Ví dụ là một bình phương ở chỗ đáng lẽ là cạnh của nó, hoặc một con số không được chia đôi ở chỗ phương pháp chia đôi.

Loại thứ ba có ích nhất. Nó cho thấy người viết đã có trong tay những con số nào, và vì vậy nó là bằng chứng cho phương pháp.

## Quy tắc của Plimpton 322

Robson dựng mỗi hàng từ một số $x$ và nghịch đảo $1/x$ của nó [@robson2001, p. 186]. Đặt
$$ \frac{b}{l} = \frac{1}{2}\left(x - \frac{1}{x}\right), \qquad \frac{d}{l} = \frac{1}{2}\left(x + \frac{1}{x}\right). $$
Khi đó $(d/l)^2 - (b/l)^2 = x \cdot (1/x) = 1$, theo hiệu hai bình phương. Vậy $b/l$, $1$ và $d/l$ là cạnh ngắn, cạnh dài và đường chéo của một tam giác vuông. Cột I là $(d/l)^2$, và các cột II và III là $b$ và $d$, nhân với một số làm mất các phân số (p. 185).

::: example ex:srcm-row-eleven (Hàng 11 từ số của nó)
Lấy $x = 2$, nên $1/x = 0;30$. Khi đó $b/l = (2 - 0;30)/2 = 0;45$ và $d/l = (2 + 0;30)/2 = 1;15$. Bình phương $(1;15)^2 = 1;33,45$ cho cột I, và tấm đất sét ghi $33\,45$ sau vị trí đầu tiên đã mất. Nhân với 60 để làm mất các phân số: $b = 45$ và $d = 1\,15$, như trong các cột II và III. Cạnh dài là $l = 60$.
:::

## Chương trình

Chương trình `examples/F12/sources/plimpton.go` làm điều này cho cả mười lăm hàng, với các phân số chính xác. Với mỗi hàng, nó lấy số $x$ trong bảng của Robson và viết $x = p/q$ ở dạng tối giản. Nó lập bộ ba $(p^2 - q^2, p^2 + q^2, 2pq)$ và chia bộ ba cho ước chung lớn nhất của nó, và điều này cho các số nguyên nhỏ nhất theo tỉ số $b : d : l$. Một hàng đúng ở các cột II và III khi cả hai là cùng một bội của bộ ba. Khi hai bội khác nhau, chương trình tin cột có bội là số chính quy, tức là không có thừa số nguyên tố nào khác 2, 3 và 5.

```go file=examples/F12/sources/plimpton.go region=recompute
x := ParseSexagesimal(r.X)
b, d, l := Triple(x)
s := new(big.Rat).SetFrac(d, l)
s.Mul(s, s)
col1 := Places(FractionPlaces(s, 20))
if col1 != r.I {
    out = append(out, Disagreement{r.N, "I", r.I, col1})
}
kb := new(big.Rat).Quo(ParseSexagesimal(r.II), new(big.Rat).SetInt(b))
kd := new(big.Rat).Quo(ParseSexagesimal(r.III), new(big.Rat).SetInt(d))
if kb.Cmp(kd) != 0 {
    switch {
    case Regular(kb) && !Regular(kd):
        out = append(out, Disagreement{r.N, "III", r.III, sexInt(kb, d)})
    case Regular(kd) && !Regular(kb):
        out = append(out, Disagreement{r.N, "II", r.II, sexInt(kd, b)})
    default:
        out = append(out, Disagreement{r.N, "II or III",
            r.II + ", " + r.III, sexInt(kd, b) + ", " + sexInt(kb, d)})
    }
}
```

Chạy trên tấm đất sét như người chép đã viết nó, chương trình in ra bảy chỗ không khớp, và không có chỗ nào khác. Đó là bảy lỗi trong Bảng 2 của Robson [@robson2001, p. 175]. Bảng dưới đây đưa ra chúng cùng lời bình của Robson, theo lời của chúng tôi, và cùng loại lỗi theo cách phân loại của chúng tôi.

| Hàng | Cột | Tấm đất sét | Tính lại | Lời bình của Robson | Loại |
| --- | --- | --- | --- | --- | --- |
| 2 | I | 56 56 58 14 56 15 | 56 56 58 14 50 06 15 | các vị trí 50 và 06 bị viết dính vào nhau | chép |
| 8 | I | 41 33 59 03 45 | 41 33 45 14 03 45 | các vị trí 45 và 14 bị cộng lại, $45 + 14 = 59$ | tính |
| 13 | I | 27 03 45 | 27 00 03 45 | vị trí trống không được đánh dấu bằng một khoảng cách | chép |
| 9 | II | 9 01 | 8 01 | 9 và 8 trông giống nhau trong chữ hình nêm | chép |
| 13 | II | 7 12 01 | 2 41 | bình phương của giá trị đúng | phương pháp |
| 15 | II hoặc III | 56, 53 | 28, 1 46 | gấp đôi hoặc một nửa giá trị đúng | phương pháp |
| 2 | III | 3 12 01 | 1 20 25 | không có quan hệ rõ ràng với giá trị đúng | chưa giải thích được |

@exr:srcm-row-nine kiểm tra hàng 9 bằng tay, và @exr:srcm-recompute yêu cầu bạn chạy chương trình.

## Các lỗi cho biết gì

Mỗi lỗi là một sự kiện nhỏ về việc làm ra tấm đất sét. Ở hàng 13, tấm đất sét có $7\,12\,01$ ở chỗ bộ ba cần $2\,41$. Ta có $2\,41 = 161$ và $161^2 = 25921 = 7 \cdot 3600 + 12 \cdot 60 + 1$. Vậy người chép đã viết một bình phương ở chỗ của cạnh của nó, và các bình phương đã ở trong tay ông khi ông làm việc. Ở hàng 15, một cột gấp đôi hoặc bằng một nửa giá trị đúng của nó, và việc chia đôi là một bước của quy tắc ở trên.

Robson gạt sang một bên bốn lỗi đơn giản, có lẽ đã nảy sinh khi người chép chép bản nháp sang tấm đất sét sạch [@robson2001, p. 178]. Khi đó một cách đọc tấm đất sét phải giải thích ba lỗi còn lại đã nảy sinh như thế nào (p. 178). Lỗi ở hàng 2 của cột III không có quan hệ đơn giản nào với giá trị đúng. Robson thuật lại rằng một số tác giả trước đó lấy nó làm điểm mấu chốt trong lập luận của họ (pp. 178-179). Mục 2.6 bàn tới lập luận đó.

::: check chk:srcm-recompute

1. Kiểm tra rằng $(1;15)^2 = 1;33,45$ bằng cách viết cả hai số dưới dạng phân số.
2. Hàng 9 của cột II thuộc loại lỗi nào, và vì sao việc tính lại không thể cho bạn biết loại lỗi nếu không có thêm bằng chứng?
3. Ở hàng 15, chứng minh rằng $28^2 + 45^2 = 53^2$, còn $56^2 + 45^2 \ne 53^2$.
:::
