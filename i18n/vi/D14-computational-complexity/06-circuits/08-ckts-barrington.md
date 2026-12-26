---
title: "Năm trạng thái là đủ"
source: content/D14-computational-complexity/06-circuits/08-ckts-barrington.md
source_hash: "2d1384a3"
translator: agent
reviewed_by: ""
---

Một máy đọc các chữ cái của $x$ theo một thứ tự cố định, và đọc một số chữ cái nhiều lần. Giữa hai lần đọc, máy chỉ giữ một ít thông tin: một trong $w$ trạng thái. Nếu $w$ là hằng số, một máy như vậy có thể tính được đến đâu? Với $w = 2$, máy tìm được tính chẵn lẻ. Hàm đa số dường như cần một bộ đếm, và do đó cần khoảng $\log n$ bit.

::: definition def:ckts-branching (Chương trình rẽ nhánh) {lean="none: Mathlib chưa có chương trình rẽ nhánh"}
Một [[branching-program|**chương trình rẽ nhánh**]] với $n$ đầu vào, *bề rộng* $w$ và *độ dài* $\ell$ là một danh sách gồm $\ell$ *lệnh* $(v_t, g_t, h_t)$ cùng với một tập $F \subseteq \{1, \dots, w\}$. Ở đây $v_t$ là một trong các đầu vào $x_1, \dots, x_n$ hoặc là một hằng, còn $g_t$ và $h_t$ là các hàm từ $\{1, \dots, w\}$ vào chính tập đó. Chương trình bắt đầu ở trạng thái $1$. Ở bước $t$, chương trình đổi trạng thái $a$ thành $g_t(a)$ nếu $v_t = 1$, và thành $h_t(a)$ nếu $v_t = 0$. Chương trình *chấp nhận* $x$ nếu trạng thái sau bước cuối cùng thuộc $F$.
:::

Với hàm chẵn lẻ, ta lấy $w = 2$, một lệnh cho mỗi đầu vào, phép đổi chỗ $1$ và $2$ làm $g_t$, hoán vị đồng nhất làm $h_t$ và $F = \{2\}$.

## Một tích ghi nhớ phép “và”

Bây giờ giả sử mọi $g_t$ và $h_t$ là các hoán vị của $\{1, 2, 3, 4, 5\}$. Ta viết một tích các hoán vị từ trái sang phải: $pq$ nghĩa là trước hết $p$, rồi $q$. Đây là thứ tự chạy của chương trình. Với $x$ cố định, chương trình là một tích các hoán vị. Ta viết $e$ cho hoán vị đồng nhất, và $(1\,2\,3\,4\,5)$ cho *5-chu trình* biến $1 \to 2 \to 3 \to 4 \to 5 \to 1$.

::: definition def:ckts-computes (Tính với một chu trình) {lean="none: Mathlib chưa có chương trình rẽ nhánh"}
Cho $\sigma$ là một 5-chu trình. Một danh sách các lệnh dùng hoán vị *tính một hàm Boole $f$ với $\sigma$* nếu tích của danh sách là $\sigma$ với mỗi $x$ có $f(x) = 1$, và là $e$ với mỗi $x$ có $f(x) = 0$.
:::

Giả sử danh sách $P$ tính $f$ với $p$, và danh sách $Q$ tính $g$ với $q$. Giả sử $P'$ và $Q'$ tính cùng các hàm đó với $p^{-1}$ và $q^{-1}$. Khi đó danh sách $P \, Q \, P' \, Q'$ có tích là
$$ p \, q \, p^{-1} q^{-1} \text{ nếu } f(x) = g(x) = 1 , \qquad \text{và } e \text{ trong trường hợp còn lại} , $$ {#eq:ckts-and}
vì $p p^{-1} = q q^{-1} = e$. Vậy danh sách này tính $f \wedge g$, nếu *hoán tử* $p \, q \, p^{-1} q^{-1}$ lại là một 5-chu trình.

::: lemma lem:ckts-commutator (Mọi 5-chu trình là hoán tử của các 5-chu trình) {lean="none: một phép kiểm tra hữu hạn, do chương trình thực hiện"}
Đặt $\alpha = (1\,2\,3\,4\,5)$ và $\beta = (1\,3\,5\,4\,2)$. Khi đó $\alpha \beta \alpha^{-1} \beta^{-1} = (1\,3\,2\,5\,4)$. Với mỗi 5-chu trình $\sigma$ có các 5-chu trình $p$ và $q$ với $p \, q \, p^{-1} q^{-1} = \sigma$.
:::

::: proof
Ta theo dõi các điểm qua $\alpha$, $\beta$, $\alpha^{-1}$ và $\beta^{-1}$:
$$ 1 \to 2 \to 1 \to 5 \to 3 , \qquad 3 \to 4 \to 2 \to 1 \to 2 , \qquad 2 \to 3 \to 5 \to 4 \to 5 , $$
$$ 5 \to 1 \to 3 \to 2 \to 4 , \qquad 4 \to 5 \to 4 \to 3 \to 1 . $$
Vậy tích là $\gamma = (1\,3\,2\,5\,4)$. Cho $\sigma = (s_1\,s_2\,s_3\,s_4\,s_5)$, và gọi $\theta$ là hoán vị với $1 \to s_1$, $3 \to s_2$, $2 \to s_3$, $5 \to s_4$, $4 \to s_5$. Khi đó $\theta^{-1} \gamma \theta = \sigma$. Đặt $p = \theta^{-1} \alpha \theta$ và $q = \theta^{-1} \beta \theta$. Đó lại là các 5-chu trình, trong đó mỗi điểm được đổi tên bằng $\theta$. Trong $p \, q \, p^{-1} q^{-1}$, mọi thừa số $\theta \theta^{-1}$ ở bên trong triệt tiêu, và còn lại $\theta^{-1} \gamma \theta = \sigma$.
:::

Một 5-chu trình là một hoán vị chẵn. Vậy $p$, $q$ và mọi tích đều thuộc *nhóm thay phiên* $A_5$ gồm $60$ hoán vị chẵn. Hoán vị $\theta$ có thể là lẻ, nhưng $\theta$ không xuất hiện trong chương trình.

## Định lý Barrington

::: theorem thm:ckts-barrington (Barrington) {lean="none: Mathlib chưa có chương trình rẽ nhánh"}
Cho $C$ là một mạch có độ sâu $D$, trong đó không cổng nào thuộc loại $\oplus$ hoặc $\leftrightarrow$. Với mỗi 5-chu trình $\sigma$ có một danh sách gồm không quá $4^D$ lệnh dùng các hoán vị trong $A_5$ và tính $C$ với $\sigma$. Nói riêng, $C$ có một chương trình rẽ nhánh với bề rộng $5$ và độ dài không vượt quá $4^D$.
:::

Đây là [[barrington-theorem|**định lý Barrington**]] [@barrington1989]. Bề rộng không phụ thuộc vào mạch.

::: proof
Bằng quy nạp theo $D$, ta chứng minh khẳng định cho mọi 5-chu trình $\sigma$ cùng một lúc, với một nút có độ sâu không vượt quá $D$.

*Độ sâu $0$.* Nút là một đầu vào hoặc một hằng $v$. Một lệnh $(v, \sigma, e)$ là đủ để tính nút này.

*Phép phủ định.* Cho một danh sách tính $f$ với $\sigma^{-1}$. Trong lệnh cuối cùng $(v, g, h)$ của danh sách, thay $g$ bằng $g \sigma$ và thay $h$ bằng $h \sigma$. Tích $\sigma^{-1}$ trở thành $e$, và tích $e$ trở thành $\sigma$. Vậy danh sách mới tính $\neg f$ với $\sigma$, và có cùng độ dài.

*Một cổng có độ sâu $D \geq 1$.* Nếu cổng không phụ thuộc vào cả hai nút của nó, thì cổng là một hằng, hoặc là giá trị hay phủ định của một nút. Khi đó khẳng định được suy ra từ các trường hợp trước. Trong trường hợp còn lại, loại của cổng là một trong $8$ hàm $a' \wedge b'$ và $\neg (a' \wedge b')$, trong đó $a'$ là $a$ hoặc $\neg a$, và $b'$ là $b$ hoặc $\neg b$. Hai hàm khác cũng phụ thuộc vào cả hai bit là $\oplus$ và $\leftrightarrow$, và ta đã loại trừ hai hàm này. Lấy $p$ và $q$ từ @lem:ckts-commutator. Theo giả thiết quy nạp và bước cho phép phủ định, $a'$ và $b'$ được tính với $p$, $q$, $p^{-1}$ và $q^{-1}$ bằng các danh sách có độ dài không vượt quá $4^{D-1}$. Theo @eq:ckts-and, bốn danh sách nối lại tính $a' \wedge b'$ với $\sigma$, bằng không quá $4 \cdot 4^{D-1} = 4^D$ lệnh. Với $\neg (a' \wedge b')$, ta làm như vậy cho $\sigma^{-1}$ rồi lấy phủ định.

*Chương trình rẽ nhánh.* Chương trình chấp nhận nếu trạng thái ở cuối khác $1$. Điều kiện này là đúng, vì $\sigma$ di chuyển điểm $1$ còn $e$ thì không.
:::

Một cổng $\oplus$ hoặc $\leftrightarrow$ là một mạch có độ sâu $2$ với ba cổng khác, chẳng hạn $a \oplus b = (a \wedge \neg b) \vee (\neg a \wedge b)$. Vậy một mạch có độ sâu $D$ với mọi loại cổng có một chương trình với độ dài không vượt quá $4^{2D} = 16^D$.

Hàm `Program` trong mã nguồn đi theo chứng minh. Một cổng được cho bằng số thứ tự của hai nút và bảng của cổng, và `both` nối bốn danh sách.

```go file=examples/D14/circuits/barrington.go region=program
// Program returns instructions whose product is s if the wire w is 1, and One if w is 0. Here s
// is a 5-cycle. No gate may be Xor or Iff.
func (c *Circuit) Program(w int, s Perm) []Step {
    if w < 2+c.N { // a constant or an input
        return []Step{{w, s, One}}
    }
    g := c.Gates[w-2-c.N]
    for i := range 4 {
        a, b := i >= 2, i%2 == 1 // the place i of the table of the gate
        switch g.Op {
        case 1 << i: // 1 only at (a, b)
            return c.both(g, a, b, s)
        case 15 ^ 1<<i: // 0 only at (a, b)
            return negate(c.both(g, a, b, s.Inverse()), s)
        }
    }
    switch g.Op { // the function depends on at most one of its bits
    case 0, 15:
        return c.Program(int(g.Op&1), s)
    case 0b1100, 0b0011:
        return c.literal(g.A, g.Op == 0b1100, s)
    case 0b1010, 0b0101:
        return c.literal(g.B, g.Op == 0b1010, s)
    }
    panic("circuits: replace the gates Xor and Iff first")
}

// both gives s if the wires of g have the values a and b, and One if not.
func (c *Circuit) both(g Gate, a, b bool, s Perm) []Step {
    t := Conjugator(Gamma, s)
    p, q := Alpha.Conjugate(t), Beta.Conjugate(t) // the commutator of p and q is s
    return slices.Concat(c.literal(g.A, a, p), c.literal(g.B, b, q),
        c.literal(g.A, a, p.Inverse()), c.literal(g.B, b, q.Inverse()))
}
```

::: example ex:ckts-barrington (Bốn lệnh cho phép “và”)
Với $\sigma = (1\,3\,2\,5\,4)$, cổng $x \wedge y$ cho chương trình
$$ (x, \alpha, e) , \quad (y, \beta, e) , \quad (x, \alpha^{-1}, e) , \quad (y, \beta^{-1}, e) . $$
@fig:ckts-barrington theo dõi năm quân cờ. Với $x = y = 1$, quân cờ $1$ kết thúc ở $3$. Với $x = 1$ và $y = 0$, chỉ $\alpha$ và $\alpha^{-1}$ tác động, và mỗi quân cờ trở về chỗ cũ.

Một mạch có độ sâu $6$ và không có cổng $\oplus$ hay $\leftrightarrow$ cho không quá $4^6 = 4096$ lệnh. Với cây đầy đủ có độ sâu $6$ gồm các cổng $\wedge$ và $\vee$, cách dựng cho đúng số lệnh này. Một chương trình có bề rộng $2^{6}$ có thể lưu nhiều hơn, nhưng ở đây $5$ trạng thái là đủ.
:::

::: figure fig:ckts-barrington {fig=d14-ckts-barrington width=0.95}
Chương trình cho $x \wedge y$. Bên trái, $x = y = 1$, và các quân cờ kết thúc theo thứ tự của chu trình $(1\,3\,2\,5\,4)$. Bên phải, $x = 1$ và $y = 0$, và mọi quân cờ trở về chỗ cũ.
:::

::: corollary cor:ckts-width-five (Bề rộng hằng số và độ sâu nhỏ) {lean="none: Mathlib chưa có chương trình rẽ nhánh"}
Với một tập $A \subseteq \{0, 1\}^*$, các phát biểu sau tương đương.

1. Tập $A$ được quyết định bởi một họ mạch có độ sâu $O(\log n)$.
2. Tập $A$ được quyết định bởi các chương trình rẽ nhánh có bề rộng $5$ và độ dài đa thức, mỗi $n$ một chương trình.
3. Với một số $w$ nào đó, tập $A$ được quyết định bởi các chương trình rẽ nhánh có bề rộng $w$ và độ dài đa thức, mỗi $n$ một chương trình.
:::

::: proof
Từ 1 đến 2: với độ sâu $D \leq c \log n + c$, độ dài không vượt quá $16^D \leq 16^c n^{4c}$ với $n \geq 1$. Từ 2 đến 3 không có gì phải chứng minh. Từ 3 đến 1: mã hóa một hàm từ $\{1, \dots, w\}$ vào chính tập đó bằng $w^2$ bit. Hàm của một lệnh phụ thuộc vào một bit. Phép hợp thành hai hàm là một mạch có cỡ là hằng số, và một cây cân bằng hợp thành $\ell$ hàm với độ sâu $O(1 + \log \ell)$.
:::

Vậy hàm đa số của $n$ bit cũng có một chương trình với bề rộng $5$ và độ dài đa thức. Để thấy rằng độ sâu $O(\log n)$ là đủ, ta đếm các chữ số $1$. Một khối có độ sâu hằng số biến ba số thành hai số có cùng tổng: số gồm các chữ số của $a \oplus b \oplus c$, và số gồm các số nhớ. Sau $O(\log n)$ tầng gồm những khối như vậy, còn lại hai số có $O(\log n)$ chữ số. Một mạch có độ sâu $O(\log n)$ cộng được hai số này và so sánh được tổng với $\frac n2$. Chương trình không cần bộ đếm. Thông tin được trải ra trên một tích dài.

::: check chk:ckts-barrington
1. Danh sách nào tính $x \vee y$ với $\sigma = (1\,3\,2\,5\,4)$? Danh sách đó dài bao nhiêu?
2. Tính $\beta \alpha \beta^{-1} \alpha^{-1}$. Hoán vị này liên hệ với $\gamma$ như thế nào?
3. Việc khẳng định được chứng minh cho mọi 5-chu trình $\sigma$ cùng một lúc được dùng ở chỗ nào trong chứng minh?
:::
