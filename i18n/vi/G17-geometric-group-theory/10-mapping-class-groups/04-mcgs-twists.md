---
title: "Phép xoắn Dehn"
source: content/G17-geometric-group-theory/10-mapping-class-groups/04-mcgs-twists.md
source_hash: "675d2636"
translator: agent
reviewed_by: ""
---

::: definition def:mcgs-twist (Phép xoắn Dehn)
Cho $a$ là một đường cong trong $S$. Chọn một phép đồng phôi $\varphi$ từ hình vành khăn $A$ đến một lân cận của $a$, bảo toàn định hướng và biến $S^1 \times \{ \frac12 \}$ thành $a$. **Phép xoắn Dehn** $T_a$ là lớp của ánh xạ bằng $\varphi T \varphi^{-1}$ trên lân cận này và là ánh xạ đồng nhất ở bên ngoài, với $T$ từ @eq:mcgs-model-twist.
:::

Không cần chọn hướng cho $a$: ai đi đến $a$ thì rẽ trái, đi một vòng, rồi đi tiếp (@fig:mcgs-twist). Viết bằng công thức, $(\theta, t) \mapsto (-\theta, 1 - t)$ bảo toàn định hướng và giao hoán với $T$. Các đường cong đẳng luân có cùng phép xoắn. Nếu $a$ là biên của một đĩa có nhiều nhất một điểm đánh dấu, thì $T_a = 1$ theo @lem:mcgs-alexander.

::: figure fig:mcgs-twist {fig=g17-mcgs-twist width=0.9}
(a) Hai sợi của một đường cong $c$ cắt $a$. (b) Các sợi của $T_a(c)$. Cả hai rẽ trái tại $a$ và chạy một vòng quanh hình vành khăn.
:::

Với $f \in \operatorname{Mod}(S)$, ánh xạ $f\varphi$ mô tả một lân cận của $f(a)$, nên từ $(f\varphi) T (f\varphi)^{-1} = f(\varphi T \varphi^{-1})f^{-1}$ ta có
$$ T_{f(a)} = f\, T_a\, f^{-1} . $$ {#eq:mcgs-conjugation}

::: example ex:mcgs-torus-twists (Mặt xuyến)
Trên $\mathbb{T}$, đường cong $b$ đi sang phải và gặp $a$. Nó rẽ trái, nên nó đi lên dọc theo $a$, và $T_a(b) = a + b$. Đường cong $a$ đi lên và rẽ trái tại $b$, ngược với hướng của $b$, nên $T_b(a) = a - b$. Vậy theo @thm:mcgs-torus
$$ T_a = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}, \qquad T_b = \begin{pmatrix} 1 & 0 \\ -1 & 1 \end{pmatrix} . $$ {#eq:mcgs-torus-twists}
:::

::: proposition prop:mcgs-twist-formula (Phép xoắn và giao điểm) {lean="none: not in Mathlib"}
Cho $a, b, c$ là các đường cong trong $S$ và $k \in \mathbb{Z}$. Khi đó
$$ i(T_a^k(c), b) \geq |k|\, i(a, b)\, i(a, c) - i(b, c), \qquad i(T_a^k(b), b) = |k|\, i(a, b)^2 . $$ {#eq:mcgs-twist-formula}
:::

::: proof
*Kế hoạch.* Ta vẽ $T_a^k(c)$ và chứng tỏ trong phủ phổ dụng rằng các giao điểm của nó với $b$ ở gần $a$ không thể khử lẫn nhau.

*Các bước rút gọn.* Nếu ta đảo ngược định hướng của $S$, thì $T_a$ trở thành $T_a^{-1}$, nên cho $k \geq 1$ (trường hợp $k = 0$ là rõ ràng). Nếu $i(a, b) = 0$, hãy đưa $b$ ra khỏi hình vành khăn của $a$. Khi đó $T_a^k(b) = b$, và cả hai khẳng định đều đúng. Nếu $i(a, c) = 0$, thì khẳng định thứ nhất đúng. Vậy cho cả ba đường cong không tầm thường, với $i(a, b), i(a, c) \geq 1$. Theo @lem:mcgs-tight-family, ta có thể giả sử rằng chúng đôi một căng với nhau. Nếu $c$ đẳng luân với $b$, ta lấy $c$ là một bản sao song song của $b$.

*Hình vẽ.* Chọn hình vành khăn của $a$ mỏng đến mức $b$ và $c$ đi ngang qua nó theo các thớ $\{ \theta \} \times [0, 1]$, và $b \cap c$ nằm ở bên ngoài. Đặt $e = T_a^k(c)$. Trong hình vành khăn, mỗi thớ của $c$ trở thành một đường xoắn ốc, gặp mỗi thớ của $b$ tại $k$ điểm. Vậy $e$ và $b$ có $N = k\, i(a, b)\, i(a, c)$ giao điểm trong, và có $i(b, c)$ giao điểm của $c$ và $b$ làm các giao điểm ngoài. Vì $T_a^k(a) = a$, các đường cong $e$ và $a$ căng với nhau.

*Các nâng.* Nghịch ảnh của hình vành khăn trong phủ phổ dụng của $S'$ gồm các dải rời nhau. Do tính căng, một nâng $\tilde e$ của $e$ và một nâng $\tilde b$ của $b$ cắt mỗi dải và mỗi đường trong hai đường biên của nó nhiều nhất một lần. Khẳng định: nếu $x$ và $y$ là hai điểm liên tiếp của $\tilde e \cap \tilde b$ dọc theo $\tilde e$, thì chúng không cùng là giao điểm trong.

Giả sử cả hai cùng là giao điểm trong. Một đường xoắn ốc gặp một thớ nhiều nhất một lần trong một dải, nên $x$ và $y$ nằm trong các dải khác nhau. Cho $D$ là đĩa nằm giữa cung của $\tilde e$ và cung của $\tilde b$ từ $x$ đến $y$. Một đường biên của một dải gặp $D$ thì cắt mỗi cung trong hai cung đúng một lần. Vậy các đường này cắt $D$ thành một tam giác tại $x$, một tam giác tại $y$, và các hình bốn cạnh ở giữa. Tam giác tại $x$ nằm giữa một thớ và một đường xoắn ốc. Vì $e$ rẽ trái, một người rời $x$ và đi dọc theo $\tilde e$ có $D$ ở bên phải. Tương tự, một người rời $y$ và đi về phía $x$ có $D$ ở bên phải. Nhưng người này đi theo chiều ngược lại, nên $D$ ở bên trái, mâu thuẫn.

*Đếm.* Xếp hai giao điểm của $e$ và $b$ vào cùng một lớp nếu chúng nâng thành các giao điểm của cùng một cặp $\tilde e, \tilde b$. Theo khẳng định trên, số giao điểm trong của một lớp nhiều hơn số giao điểm ngoài của nó nhiều nhất là một. Nếu một phép biến đổi phủ $\neq 1$ bảo toàn cả $\tilde e$ và $\tilde b$, thì các giao điểm của cặp này lặp lại theo một chu kỳ. Khi đó số giao điểm trong của lớp không vượt quá số giao điểm ngoài. Bây giờ đẩy $e$ qua các đa giác hai đỉnh cho đến khi $e$ và $b$ căng với nhau. Mỗi lần đẩy khử hai giao điểm của cùng một lớp. Cuối cùng, mỗi lớp có nhiều nhất một giao điểm, theo chứng minh của @thm:mcgs-bigon, và một lớp có chu kỳ không có giao điểm nào. Tính chẵn lẻ trong một lớp không đổi. Vậy từ một lớp có $m$ giao điểm trong và $n$ giao điểm ngoài, còn lại ít nhất $m - n$ giao điểm. Tổng trên mọi lớp là $i(e, b) \geq N - i(b, c)$.

Với $c$ song song với $b$, bất đẳng thức này là $i(e, b) \geq k\, i(a, b)^2$. Hình vẽ có đúng chừng ấy giao điểm, nên có dấu bằng.
:::

::: corollary cor:mcgs-twist-facts (Phép xoắn bằng nhau và giao hoán) {lean="none: not in Mathlib"}
1. Nếu $a$ không tầm thường, thì $T_a$ có cấp vô hạn.
2. Với các đường cong cốt yếu $a, b$, ta có $T_a = T_b$ khi và chỉ khi $a$ và $b$ đẳng luân với nhau.
3. Đẳng thức $T_aT_b = T_bT_a$ đúng khi và chỉ khi $i(a, b) = 0$.
:::

::: proof
1. Nếu $a$ cốt yếu, lấy $b$ với $i(a, b) \geq 1$ từ @lem:mcgs-partner. Với $k \neq 0$, ta có $i(T_a^k(b), b) \neq 0 = i(b, b)$, nên $T_a^k \neq 1$. Nếu $a$ ngoại biên, thì không đường cong nào cắt nó. Khi đó hãy dán một mặt xuyến có một lỗ vào mỗi đường tròn biên của $S$. Các ánh xạ của $S$ mở rộng bằng ánh xạ đồng nhất lên mặt lớn hơn, và ở đó $a$ cốt yếu.
2. Cho $a, b$ không đẳng luân với nhau. Nếu $i(a, b) \geq 1$, thì $T_a(b) \neq b = T_b(b)$. Nếu $i(a, b) = 0$, lấy $c$ từ phần 2 của @lem:mcgs-partner. Khi đó $T_a(c) \neq c = T_b(c)$.
3. Nếu $i(a, b) = 0$, thì các phép xoắn chỉ tác động trong các hình vành khăn rời nhau, nên chúng giao hoán. Ngược lại, giả sử chúng giao hoán và $i(a, b) \geq 1$, nên cả hai đường cong đều cốt yếu. Theo @eq:mcgs-conjugation, phép xoắn dọc theo $T_a(b)$ là $T_aT_bT_a^{-1} = T_b$, nên $T_a(b)$ đẳng luân với $b$ theo phần 2. Nhưng $i(T_a(b), b) = i(a, b)^2 \neq 0$.
:::

::: proposition prop:mcgs-braid-relation (Hệ thức bện) {lean="none: not in Mathlib"}
Cho $i(a, b) = 1$. Khi đó $T_aT_b(a) = b$ và
$$ T_aT_bT_a = T_bT_aT_b . $$ {#eq:mcgs-braid-relation}
:::

::: proof
Cho $a$ và $b$ cắt nhau đúng một lần, với $b \cdot a = 1$. Một lân cận $N$ của $a \cup b$ là một mặt xuyến có một lỗ, và phần trong của nó là $\mathbb{T} \setminus \{ 0 \}$. Vậy theo @prop:mcgs-torus-curves, lớp trong $\mathbb{Z}^2$ xác định một đường cong trong $N$, sai khác đẳng luân. Theo @eq:mcgs-torus-twists, $T_b(a) = a - b$ và $T_a(a - b) = a - (a + b) = -b$. Vậy $T_aT_b(a) = b$ (@fig:mcgs-braid). Theo @eq:mcgs-conjugation, $T_b = (T_aT_b)T_a(T_aT_b)^{-1}$, và đây là điều cần chứng minh.
:::

::: figure fig:mcgs-braid {fig=g17-mcgs-braid width=1.0}
Một mặt xuyến có một lỗ, vẽ dưới dạng một hình vuông có lỗ ở các góc. (a) Các đường cong $a$ và $b$. (b) Ảnh $T_b(a)$ có hệ số góc $-1$. (c) Đường cong $T_aT_b(a)$, là $b$ với hướng ngược lại.
:::

Trên mặt xuyến, cả hai vế là ma trận $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$, có bình phương là $-1$. Vậy trên mỗi mặt, $(T_aT_bT_a)^2$ biến $a$ thành $a$ và đảo ngược hướng của nó. Trong $\operatorname{Mod}(\mathbb{T})$, ta còn được $(T_aT_b)^6 = (T_aT_bT_a)^4 = 1$.

Nhóm $\pi_1(\mathbb{T} \setminus \{ 0 \})$ là tự do trên $a$ và $b$. Sai khác liên hợp, một đường cong là một từ cyclic, và các phép xoắn thay các chữ cái. Trong chương trình, một chữ hoa có nghĩa là phần tử nghịch đảo.

::: algorithm alg:mcgs-twist (Phép xoắn trên các từ)
**Đầu vào:** từ cyclic $w$ của một đường cong trong $\mathbb{T} \setminus \{ 0 \}$. **Đầu ra:** các từ của $T_a(w)$ và $T_b(w)$.

1. Với $T_a$, thay $b$ bởi $ba$; với $T_b$, thay $a$ bởi $ab^{-1}$; và thay các chữ cái nghịch đảo bởi các từ nghịch đảo.
2. Khử các chữ cái kề nhau và nghịch đảo của nhau, kể cả chữ cái cuối với chữ cái đầu.
:::

```go file=examples/G17/mapping_class/twist.go region=twist
// The images of the letters under the twists. A capital letter is the inverse of the small one.
var (
    TwistA = map[byte]string{'a': "a", 'A': "A", 'b': "ba", 'B': "AB"}
    TwistB = map[byte]string{'b': "b", 'B': "B", 'a': "aB", 'A': "bA"}
)

// Apply replaces each letter of the cyclic word w by its image and cancels.
func Apply(image map[byte]string, w string) string {
    out := Substitute(image, w)
    for len(out) > 1 && out[0] == out[len(out)-1]^32 {
        out = out[1 : len(out)-1]
    }
    return out
}

// Substitute does the same for a word that is not cyclic.
func Substitute(image map[byte]string, w string) string {
    var out []byte
    for i := range len(w) {
        for _, c := range []byte(image[w[i]]) {
            if n := len(out); n > 0 && out[n-1] == c^32 {
                out = out[:n-1]
            } else {
                out = append(out, c)
            }
        }
    }
    return string(out)
}
```

Với một đường cong, các chữ cái $b^{\pm1}$ của từ cyclic rút gọn đếm các giao điểm với $a$, và các chữ cái $a^{\pm1}$ đếm các giao điểm với $b$. Từ $a$ trở thành $ab$ dưới $T_b^{-1}$ và $aba$ dưới $T_aT_b^{-1}$. Bước tiếp theo cho $ababaaba$ với lớp $5a + 3b$.

::: check chk:mcgs-twists
1. Tính $T_a^3(b)$ và $T_a^{-1}(b)$ trên mặt xuyến, và kiểm tra @eq:mcgs-twist-formula.
2. Cho $i(a, b) = 3$. Các đường cong $T_a^2(b)$ và $b$ có ít nhất bao nhiêu giao điểm?
:::
