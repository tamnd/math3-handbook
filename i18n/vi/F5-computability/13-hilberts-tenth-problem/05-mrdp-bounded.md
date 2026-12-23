---
title: "Lượng từ với mọi bị chặn"
source: content/F5-computability/13-hilberts-tenth-problem/05-mrdp-bounded.md
source_hash: "19127c5c"
translator: agent
reviewed_by: ""
---

Phép hội, phép tuyển và $\exists$ giữ cho một quan hệ là Diophantus (@prop:mrdp-closure). Một lượng từ với mọi bị chặn $\forall k \le y$ là hội của $y + 1$ điều kiện, nhưng $y$ là một biến, nên phép hội này không có độ dài cố định. Định lý lượng từ bị chặn gói mọi nhân chứng vào một số duy nhất nhờ định lý phần dư Trung Hoa. Davis, Putnam và Robinson chứng minh nó cho các quan hệ Diophantus mũ [@davisputnamrobinson1961], và Davis đưa ra dạng thuần Diophantus dưới đây [@davis1973].

::: theorem thm:mrdp-bounded (Định lý lượng từ bị chặn) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $P(y, u, k, x_1, \dots, x_m, a_1, \dots, a_n)$ là một đa thức với hệ số nguyên. Khi đó quan hệ
$$ R(y, u, a) \iff \forall k \, (1 \le k \le y \to \exists x_1 \le u \cdots \exists x_m \le u \; P(y, u, k, x, a) = 0) $$
trên $\mathbb{N}^{2 + n}$ là Diophantus.
:::

::: proof
Gọi $C$ là tổng các giá trị tuyệt đối của các hệ số của $P$, gọi $D$ là bậc của nó, và đặt $Q = C (y + u + a_1 + \cdots + a_n + 1)^D + y + u$. Với $k \le y$ và $x_i \le u$, mỗi đơn thức có giá trị tuyệt đối nhiều nhất là $(y + u + \sum a_i + 1)^D$, nên $|P(y, u, k, x, a)| < Q$. Ta chứng minh rằng $R(y, u, a)$ đúng khi và chỉ khi có $c, t, e_1, \dots, e_m$ với

1. $t = Q!$,
2. $1 + c t = \prod_{k = 1}^{y} (1 + k t)$,
3. $1 + c t$ chia hết $\prod_{j = 0}^{u} (e_i - j)$ với $i = 1, \dots, m$,
4. $1 + c t$ chia hết $P(y, u, c, e_1, \dots, e_m, a)$ trong $\mathbb{Z}$.

Giả sử (1) đến (4) đúng, và cố định $k$ với $1 \le k \le y$. Gọi $p$ là một ước nguyên tố của $1 + kt$. Khi đó $p \nmid t$, nên $p > Q$, vì $t = Q!$. Theo (2), $p \mid 1 + ct$, nên $ct \equiv -1 \equiv kt \pmod p$ và $c \equiv k \pmod p$. Gọi $x_i$ là số dư của $e_i$ modulo $p$. Theo (3), $p \mid e_i - j$ với một $j \le u < p$ nào đó, nên $x_i = j \le u$. Theo (4), $P(y, u, k, x, a) \equiv P(y, u, c, e, a) \equiv 0 \pmod p$. Vì $|P(y, u, k, x, a)| < Q < p$, ta có $P(y, u, k, x, a) = 0$.

Ngược lại, giả sử $R(y, u, a)$, với các nhân chứng $x_{k, i} \le u$ cho mỗi $k$. Đặt $t = Q!$. Vì $\prod_k (1 + kt) \equiv 1 \pmod t$, (2) xác định $c$. Các modulo $1 + kt$ đôi một nguyên tố cùng nhau: một số nguyên tố chia hết $1 + kt$ và $1 + lt$ với $k < l$ thì chia hết $l(1 + kt) - k(1 + lt) = l - k < Q$, nên nó chia hết $t$, điều này không thể xảy ra. Ngoài ra $ct \equiv kt \pmod{1 + kt}$ và $\gcd(t, 1 + kt) = 1$, nên $c \equiv k \pmod{1 + kt}$. Theo định lý phần dư Trung Hoa, ta chọn $e_i$ với $e_i \equiv x_{k, i} \pmod{1 + kt}$ với mọi $k$. Khi đó $1 + kt$ chia hết thừa số $e_i - x_{k, i}$ của tích trong (3), và $P(y, u, c, e, a) \equiv P(y, u, k, x_k, a) = 0 \pmod{1 + kt}$. Vì các modulo đôi một nguyên tố cùng nhau, tích $1 + ct$ của chúng chia hết cả hai, và ta được (3) và (4).

Mỗi điều kiện đều là Diophantus. Trong (1), $Q$ là một đa thức theo $y, u, a$, và $t = Q!$ là Diophantus theo @prop:mrdp-binomial. Tích trong (2) có dạng $\prod_{k = 1}^{y} (a + bk)$ với $a = 1$ và $b = t \ge 1$. Tích trong (3) bằng $0$ nếu $e_i \le u$, và bằng $(u + 1)! \binom{e_i}{u + 1}$ nếu $e_i > u$. Quan hệ chia hết là Diophantus (@sec:mrdp-problem). Trong $\mathbb{Z}$ nó có nghĩa là $P = (1 + ct)(f - g)$ với các $f, g \in \mathbb{N}$ nào đó, một phương trình sau khi các hạng tử âm được chuyển vế, và @prop:mrdp-closure ghép các phần lại với nhau.
:::

@fig:mrdp-bounded minh họa việc gói cho quan hệ đồ chơi $\forall k \, (1 \le k \le 3 \to \exists x \; x = k^2)$, với $t = 6$ thay cho $Q!$, vốn quá lớn để vẽ.

::: figure fig:mrdp-bounded {fig=f5-mrdp-bounded width=1.0}
Gói các nhân chứng $1, 4, 9$ của $x = k^2$ với $k = 1, 2, 3$, với $t = 6$. Các modulo là $7, 13, 19$ và $1 + 6c = 1729$ cho $c = 288$, là $1, 2, 3$ modulo các số đó. Nhân chứng $e = 1681$ là $1, 4, 9$ modulo các số đó, nên $1729 \mid e - c^2$, một điều kiện thay cho ba.
:::

`Pack` trong gói Go tính $c$ và $e$.

Có thể bỏ cận $u$ cho các nhân chứng, và $k$ có thể bắt đầu từ $0$.

::: corollary cor:mrdp-bounded (Lượng từ với mọi bị chặn) {lean="none: chứng minh cần định lý lượng từ bị chặn, mà thư viện này chưa phát biểu"}
Nếu $R(k, y, a) \subseteq \mathbb{N}^{2 + n}$ là Diophantus, thì $\{ (y, a) : \forall k \le y \; R(k, y, a) \}$ cũng vậy.
:::

::: proof
Cho $R(k, y, a) \iff \exists x \, P(k, y, a, x) = 0$. Nếu $\forall k \le y \, R(k, y, a)$, gọi $u$ là thành phần lớn nhất trong các nhân chứng đã chọn cho $k = 0, \dots, y$. Vậy $\forall k \le y \, R$ đúng khi và chỉ khi $\exists u \, \forall k \le y \, \exists x \le u \, P = 0$. Đặt $y' = y + 1$ và $k' = k + 1$; khi đó $k'$ chạy qua $1, \dots, y'$, và $P(k' - 1, y' - 1, a, x)$ là một đa thức theo $y', k', x, a$. Áp dụng @thm:mrdp-bounded rồi chiếu bỏ $u$ và $y'$.
:::

Năm 1953 Davis chứng minh rằng mọi tập c.e. đều có dạng $\{ a : \exists y \, \forall k \le y \, \exists x \, P(a, k, y, x) = 0 \}$, dạng chuẩn của ông [@davis1953]. Theo hệ quả trên, lượng từ $\forall$ bị chặn của dạng này là vô hại một khi phép lũy thừa là Diophantus. Năm 1961 Davis, Putnam và Robinson chứng minh rằng mọi tập c.e. đều là Diophantus mũ [@davisputnamrobinson1961]. Năm 1952 Robinson đã chỉ ra rằng chỉ cần một quan hệ Diophantus có tốc độ tăng theo hàm mũ là đủ làm cho $m = n^k$ là Diophantus [@robinson1952]. Năm 1970 Matiyasevich tìm ra một quan hệ như vậy, $v = F_{2u}$ với $F$ là các số Fibonacci [@matiyasevich1970].

::: check chk:mrdp-bounded
1. Trong chứng minh, vì sao mọi ước nguyên tố của $1 + kt$ phải lớn hơn $Q$?
2. Với $t = 6$ và $y = 3$, hãy kiểm tra rằng $c = 288$ thỏa $c \equiv 3 \pmod{19}$.
3. Vì sao chứng minh cần cận $u$?
:::
