---
title: "Cuộc trao đổi khóa và người đứng giữa"
source: content/C9-cryptography/06-discrete-logarithms/01-dlgc-opening.md
source_hash: "567e8f24"
translator: agent
reviewed_by: ""
---

Năm 1976, Diffie và Hellman chỉ ra cách hai bên không có chung bí mật nào thỏa thuận được một bí mật chung qua một đường truyền công khai [@diffie1976]. T1 gặp cuộc trao đổi này như một tính chất của các chỉ số modulo một số nguyên tố. Mục này phát biểu cuộc trao đổi cho một nhóm, nói một kẻ nghe lén biết được gì từ cuộc trao đổi, và chỉ ra một kẻ tấn công sửa được các thông điệp làm được gì với cuộc trao đổi. Câu trả lời cho câu hỏi thứ nhất là chủ đề của mục sau. Câu trả lời cho câu hỏi thứ hai là cuộc trao đổi thuần túy hoàn toàn không bảo vệ được gì trước một kẻ tấn công như vậy.

## Cuộc trao đổi

Cho $\mathbb{G}$ là một nhóm cyclic cấp nguyên tố $q$ với phần tử sinh $g$. Bộ mô tả $(\mathbb{G}, q, g)$ là công khai, và cả hai bên đều biết bộ mô tả này.

1. Alice rút $a \leftarrow \mathbb{Z}/q\mathbb{Z}$ và gửi $A = g^a$.
2. Bob rút $b \leftarrow \mathbb{Z}/q\mathbb{Z}$ và gửi $B = g^b$.
3. Alice tính $K = B^a$, và Bob tính $K = A^b$.

Hai giá trị này trùng nhau, vì $B^a = g^{ba} = g^{ab} = A^b$. Mỗi bên làm một phép lũy thừa để tính giá trị của chính mình và một phép lũy thừa với giá trị nhận được, nên mỗi bên tốn hai phép lũy thừa, mỗi phép khoảng $2 \log_2 q$ phép nhân bằng phép bình phương lặp. Hai bên giữ bí mật $a$ và $b$, và rút các số mũ mới cho mỗi cuộc trao đổi.

::: example ex:dlgc-exchange (Cuộc trao đổi trong nhóm mẫu)
Trong nhóm mẫu, tức là nhóm các bình phương modulo $2039$ với $g = 4$ có cấp $q = 1019$, lấy $a = 123$ và $b = 456$. Khi đó
$$ A = 4^{123} \bmod 2039 = 572, \qquad B = 4^{456} \bmod 2039 = 1777 , $$
và
$$ K = 1777^{123} \bmod 2039 = 572^{456} \bmod 2039 = 348 . $$
Một kẻ nghe lén thấy $572$ và $1777$. Để tìm $348$ theo cách hiển nhiên, kẻ nghe lén cần tìm $123$ từ $572$ hoặc $456$ từ $1777$, tức là một lôgarit rời rạc trong một nhóm cấp $1019$.
:::

Chương trình tính cuộc trao đổi theo cùng cách đó. Hàm `Middle` của chương trình thuộc về cuộc tấn công ở dưới.

```go file=examples/C9/dlog/dlog.go region=exchange
// Exchange returns the public values A = g^a and B = g^b and the shared
// value g^(ab), computed by Alice as B^a.
func Exchange(gr Group, a, b *big.Int) (A, B, K *big.Int) {
    A = gr.Exp(gr.G, a)
    B = gr.Exp(gr.G, b)
    K = gr.Exp(B, a)
    return A, B, K
}

// Middle returns the keys of an adversary with exponent e who replaces A and
// B by E = g^e: the key E^a that Alice shares with it, and the key E^b that
// Bob shares with it.
func Middle(gr Group, a, b, e *big.Int) (E, KA, KB *big.Int) {
    E = gr.Exp(gr.G, e)
    return E, gr.Exp(E, a), gr.Exp(E, b)
}
```

## Kẻ nghe lén biết được gì

Một kẻ nghe lén thấy bản ghi $(g^a, g^b)$. Ta đòi hỏi kẻ nghe lén không làm được điều gì? Đòi hỏi yếu nhất là kẻ nghe lén không tính được $g^{ab}$. Đây là bài toán Diffie-Hellman tính toán của @def:dlgc-cdh, và bài toán này khó không hơn bài toán tìm $a$: khi biết $a$, kẻ nghe lén tính được $(g^b)^a = g^{ab}$. Nhưng hai bên muốn dùng $K$ làm khóa, và một khóa chỉ khó tính vẫn có thể làm lộ một số bit. Đòi hỏi mạnh là $K$ trông như một phần tử phân phối đều đối với kẻ nghe lén. Đây là bài toán quyết định của @def:dlgc-ddh. Nếu chỉ có giả thiết tính toán, ta vẫn có thể tạo một khóa từ $K$ bằng một hàm băm trong mô hình tiên tri ngẫu nhiên, như @prop:dlgc-hashed-elgamal làm cho phép mã hóa.

Cả hai đòi hỏi đều nói về một kẻ nghe lén chỉ đọc. Hai đòi hỏi này không nói gì về một kẻ tấn công còn viết được thông điệp.

## Người đứng giữa

Giả sử kẻ tấn công điều khiển đường truyền: kẻ tấn công chặn được một thông điệp, và gửi được một thông điệp của chính mình dưới tên của bất kỳ bên nào. Alice và Bob không có cách nào biết một phần tử của nhóm đến từ đâu, vì mọi phần tử trông như nhau.

::: proposition prop:dlgc-man-in-the-middle (Người đứng giữa)
Trong cuộc trao đổi ở trên, giả sử một kẻ tấn công rút $e \leftarrow \mathbb{Z}/q\mathbb{Z}$, chặn $A$ và $B$, và gửi $E = g^e$ cho cả hai bên. Khi đó:

1. Alice giữ khóa $K_A = g^{ae}$ và Bob giữ khóa $K_B = g^{be}$, và kẻ tấn công tính được cả hai khóa, dưới dạng $A^e$ và $B^e$.
2. Những gì Alice thấy, tức là $a$ và phần tử Alice nhận được, có cùng phân phối như trong một cuộc trao đổi không có kẻ tấn công, và với Bob cũng vậy.
:::

::: proof
1. Alice tính $E^a = g^{ea}$, và kẻ tấn công tính $A^e = g^{ae}$, là cùng một phần tử. Tương tự, Bob tính $E^b = g^{eb} = B^e$.

2. Khi không có kẻ tấn công, Alice thấy $a$ và $B = g^b$, trong đó $a$ và $b$ độc lập và phân phối đều trên $\mathbb{Z}/q\mathbb{Z}$. Khi có kẻ tấn công, Alice thấy $a$ và $E = g^e$, trong đó $e$ phân phối đều và độc lập với $a$. Hai cặp này có cùng phân phối. Trường hợp của Bob cũng vậy, với $b$ thay cho $a$.
:::

Cuộc tấn công này được gọi là **tấn công người đứng giữa**. Sau cuộc trao đổi, kẻ tấn công đọc và sửa được mọi dữ liệu truyền sau đó. Khi Alice gửi một thông điệp được mã hóa dưới $K_A$, kẻ tấn công giải mã thông điệp đó, đọc hoặc sửa thông điệp, mã hóa lại thông điệp dưới $K_B$, rồi chuyển tiếp cho Bob. Phần 2 của mệnh đề nói rằng không phép kiểm tra nào trên phần tử nhận được có thể làm lộ cuộc tấn công, vì phần tử nhận được có cùng phân phối với một phần tử trung thực.

::: example ex:dlgc-middle (Người đứng giữa trong nhóm mẫu)
Lấy $a = 123$ và $b = 456$ như trước, và cho kẻ tấn công chọn $e = 789$, vậy $E = 4^{789} \bmod 2039 = 1332$. Alice tính $1332^{123} \bmod 2039 = 386$, và Bob tính $1332^{456} \bmod 2039 = 360$. Kẻ tấn công tính $572^{789} \bmod 2039 = 386$ và $1777^{789} \bmod 2039 = 360$. Alice và Bob tin rằng họ dùng chung một khóa, nhưng họ giữ hai khóa khác nhau, và kẻ tấn công giữ cả hai khóa. @fig:dlgc-middle cho thấy lần chạy này, và phép thử của chương trình kiểm tra các con số.
:::

Mệnh đề này không phá bài toán nào trong các bài toán của mục sau. Kẻ tấn công không tính lôgarit nào. Kẻ tấn công lợi dụng việc cuộc trao đổi không cho biết ai đã gửi mỗi phần tử. Vì vậy cách chữa không phải là một nhóm lớn hơn mà là xác thực: mỗi bên phải kiểm tra được rằng phần tử mình nhận được đến từ bên kia. Chương 8 đưa ra công cụ cho việc này, chữ ký số, và với chữ ký số thì cuộc trao đổi có thể được xác thực. Cho đến lúc đó, mọi phát biểu của chương này về cuộc trao đổi đều nói về một kẻ nghe lén chỉ đọc.

::: check chk:dlgc-opening
Trong nhóm mẫu, tìm các giá trị công khai và khóa chung với $a = 5$ và $b = 7$. Giả sử kẻ tấn công chỉ thay phần tử mà Alice nhận được bằng $E = g^e$, và chuyển tiếp $A$ cho Bob mà không sửa. Mỗi bên giữ khóa nào, và kẻ tấn công biết khóa nào trong các khóa đó?
:::
