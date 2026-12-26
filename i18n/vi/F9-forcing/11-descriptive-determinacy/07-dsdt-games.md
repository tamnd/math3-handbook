---
title: "Trò chơi vô hạn"
source: content/F9-forcing/11-descriptive-determinacy/07-dsdt-games.md
source_hash: "e8cf3f43"
translator: agent
reviewed_by: ""
---

Bây giờ ta làm cho những từ ngữ của Mục 11.1 trở nên chính xác. Cho đến hết @thm:dsdt-gale-stewart, mục này dùng ZF.

## Chiến lược

::: definition def:dsdt-strategy (Trò chơi và chiến lược)
Cho $X$ là một tập khác rỗng và $A \subseteq X^\omega$. Trong **trò chơi vô hạn** $G_X(A)$, hai người chơi luân phiên chọn các phần tử của $X$: người chơi I chọn $x_0$, người chơi II chọn $x_1$, người chơi I chọn $x_2$, và cứ thế tiếp tục. Dãy $x = (x_0, x_1, x_2, \dots)$ là *ván*. Người chơi I thắng ván đó nếu $x \in A$, và II thắng ván đó nếu $x \notin A$. Với $X = \omega$, ta viết $G(A)$.

Một *chiến lược* của I là một hàm $\tau$ từ các dãy hữu hạn có độ dài chẵn vào $X$. Một ván *đi theo* $\tau$ nếu $x_{2k} = \tau(x \restriction 2k)$ với mọi $k$. Một chiến lược của II là một hàm $\rho$ từ các dãy hữu hạn có độ dài lẻ vào $X$, và một ván đi theo $\rho$ nếu $x_{2k + 1} = \rho(x \restriction (2k + 1))$ với mọi $k$. Một **chiến lược thắng** là một chiến lược sao cho người chơi dùng nó thắng mọi ván đi theo nó. Trò chơi là một **trò chơi xác định** nếu một trong hai người chơi có chiến lược thắng.
:::

Cho đến nay, chữ $G$ được dùng để chỉ một bộ lọc generic, và trong $M[G]$ nó vẫn có nghĩa đó. Từ đây trở đi, $G(A)$ là một trò chơi. Các dãy hữu hạn cũng được gọi là *thế*.

Không thể có chuyện cả hai người chơi đều có chiến lược thắng: có một ván đi theo cả hai chiến lược, và chỉ một người chơi thắng ván đó. Vậy từ “II có chiến lược thắng” suy ra “I không có chiến lược thắng”. Chiều ngược lại chính là câu hỏi về tính xác định.

Nếu một nước đi bị cấm, thì người chơi đi nước bị cấm đầu tiên sẽ thua. Ta đưa quy định này vào $A$.

## Trò chơi mở

Tập $X^\omega$ có tôpô với các tập mở cơ sở $[p] = \{x : p \subseteq x\}$, giống như với $X = \omega$. Người chơi I thắng một trò chơi có tập $A$ mở nếu I đạt đến một thế $p$ với $[p] \subseteq A$. Vậy trong mỗi ván mà I thắng, I đã thắng sau hữu hạn nước đi. Điều này đủ để đi lùi từ cuối trở về, nhưng bây giờ các bước được đếm bằng số thứ tự.

::: theorem thm:dsdt-gale-stewart (Gale và Stewart)
Cho $X$ là một tập có một thứ tự tốt, và cho $A \subseteq X^\omega$ là tập mở hoặc tập đóng. Khi đó $G_X(A)$ là trò chơi xác định. Đây là một định lý của ZF.
:::

::: proof
Cho $A$ là tập mở. Ta định nghĩa các tập $W_\alpha$ gồm những thế bằng đệ quy trên các số thứ tự. Cho $W_0$ là tập các thế $p$ với $[p] \subseteq A$. Với $\alpha > 0$, đặt $W_{< \alpha} = \bigcup_{\beta < \alpha} W_\beta$. Một thế $p$ thuộc $W_\alpha$ nếu

- ta có $p \in W_{< \alpha}$, hoặc
- đến lượt I đi trong thế $p$, và $p^\frown m \in W_{< \alpha}$ với một $m \in X$ nào đó, hoặc
- đến lượt II đi trong thế $p$, và $p^\frown m \in W_{< \alpha}$ với mọi $m \in X$.

Đặt $W = \bigcup_\alpha W_\alpha$. *Hạng* của $p \in W$ là số $\alpha$ nhỏ nhất với $p \in W_\alpha$.

*Trường hợp 1: $\emptyset \in W$.* Người chơi I đi như sau: trong một thế thuộc $W$ có hạng dương, I đi nước nhỏ nhất dẫn đến một hạng nhỏ hơn. Mỗi nước đi của II từ một thế thuộc $W$ có hạng dương cũng dẫn đến một hạng nhỏ hơn. Vậy các hạng giảm cho đến khi hạng bằng $0$, sau hữu hạn nước đi. Khi đó ván thuộc $A$, dù sau đó có xảy ra điều gì. Vậy I có chiến lược thắng.

*Trường hợp 2: $\emptyset \notin W$.* Nếu $p \notin W$ và đến lượt I đi, thì mọi $p^\frown m$ đều nằm ngoài $W$. Nếu $p \notin W$ và đến lượt II đi, thì có một $p^\frown m$ nằm ngoài $W$. Nếu không, mỗi $p^\frown m$ sẽ có một hạng, và $p$ sẽ thuộc $W_\alpha$ với mỗi $\alpha$ lớn hơn tất cả các hạng này. Vậy II luôn đi nước nhỏ nhất để vẫn ở ngoài $W$. Cho $x$ là một ván như vậy, và giả sử $x \in A$. Vì $A$ mở, ta có $[x \restriction n] \subseteq A$ với một $n$ nào đó, nên $x \restriction n \in W_0$. Đây là một mâu thuẫn. Vậy II có chiến lược thắng.

*Tập đóng.* Nếu $A$ là tập đóng, thì II là người chơi vì một tập mở. Ta đổi vai hai người chơi trong chứng minh.
:::

Đây là **định lý Gale-Stewart**. Thứ tự tốt của $X$ chọn ra nước đi tốt nhỏ nhất, nên ta không cần tiên đề chọn.

::: example ex:dsdt-open-ranks (Một trò chơi mở với các hạng vô hạn)
Người chơi I đi nước đầu tiên, và nước này không có ý nghĩa gì. Sau đó II nêu một số $n$. Người chơi I thắng nếu mỗi nước trong $n$ nước đi tiếp theo của I đều là $1$. I làm được điều này, dù II đi thế nào. Các hạng là gì? @fig:dsdt-open-game cho thấy các hạng này.

Cho $r_k$ là hạng của một thế mà trong đó đến lượt I đi và I còn phải viết $k$ số $1$. Khi đó $r_0 = 0$ và $r_1 = 1$. Với $k \ge 2$, I viết một số $1$, sau đó II đi một nước bất kỳ, và sau đó I còn cần $k - 1$ số $1$. Vậy $r_k = r_{k - 1} + 2$, và $r_k = 2k - 1$ với $k \ge 1$. Trong thế trước khi II nêu $n$, mọi số $r_n$ đều phải nhỏ hơn hạng, và hạng là $\omega$. Vậy hạng của thế rỗng là $\omega + 1$.

Hạng $\omega$ nói rằng: I sẽ thắng sau hữu hạn nước đi, nhưng trước khi II lên tiếng thì không ai biết là bao nhiêu nước.
:::

::: figure fig:dsdt-open-game {fig=f9-dsdt-open-game width=0.95}
Các hạng trong @ex:dsdt-open-ranks. Hình tròn là một thế mà trong đó đến lượt I đi, và hình vuông là một thế mà trong đó đến lượt II đi. Mỗi nước đi tốt của I và mỗi nước đi của II làm hạng giảm. Từ $\omega$, nước đi của II dẫn đến một trong vô hạn hạng hữu hạn.
:::

## Trò chơi hữu hạn dưới dạng chương trình

Nếu mỗi ván có độ dài $n$ và chỉ có hữu hạn nước đi có thể, thì không cần đến số thứ tự.

::: algorithm alg:dsdt-finite-game (Tìm người thắng bằng quy nạp lùi)
*Đầu vào:* một độ dài $n$, số $k$ các nước đi có thể, một tập các ván mà I thắng, và một thế $p$. *Đầu ra:* người chơi có cách chơi để chắc chắn thắng từ $p$.

1. Nếu $p$ có độ dài $n$, xem I có thắng ván này không, rồi dừng.
2. Cho $P$ là người chơi đến lượt đi. Với mỗi nước đi $m < k$, tìm người thắng từ $p^\frown m$ bằng chính thuật toán này. Nếu đó là $P$, thì câu trả lời là $P$, và ta dừng.
3. Câu trả lời là người chơi kia.
:::

```go file=examples/F9/games/games.go region=winner
if len(p) == g.N {
    if g.Win(p) {
        return I
    }
    return II
}
mover := Player(len(p) % 2)
for m := 0; m < g.K; m++ {
    if g.Winner(append(p, m)) == mover {
        return mover
    }
}
return 1 - mover
```

Kiểu `Game` có độ dài `N`, số `K` các nước đi và hàm `Win`. Lời gọi `append(p, m)` tạo ra thế sau nước đi đó. Vòng lặp kết thúc ngay khi người chơi đến lượt đi tìm thấy một nước đi thắng đầu tiên. Cũng phép đệ quy này cho một chiến lược: trong các nước dẫn đến một thế mà mình thắng, đi nước tìm thấy đầu tiên. Trò chơi năm bit ở đầu chương có $63$ thế, và I thắng ở $30$ thế trong số đó. Các phép thử của gói chương trình `examples/F9/games` kiểm tra bảng trong @ex:dsdt-table, và cho chiến lược đấu với mọi cách đi có thể của người chơi kia.

## Một trò chơi không có tính xác định

::: proposition prop:dsdt-undetermined (Tiên đề chọn cho một trò chơi không có tính xác định)
Giả sử tiên đề chọn. Khi đó có một tập $A \subseteq \mathcal{N}$ sao cho $G(A)$ không là trò chơi xác định.
:::

::: proof
Một chiến lược là một hàm từ một tập đếm được vào $\omega$. Vậy mỗi người chơi có $2^{\aleph_0}$ chiến lược. Cho $(\tau_\alpha)$ và $(\rho_\alpha)$ với $\alpha < 2^{\aleph_0}$ là các danh sách những chiến lược của I và của II. Với một chiến lược cho trước của một người chơi, các nước đi của người chơi kia là tự do, và các nước đi khác nhau cho các ván khác nhau. Vậy có $2^{\aleph_0}$ ván đi theo mỗi chiến lược.

Bằng đệ quy theo $\alpha$, ta chọn hai ván. Cho $a_\alpha$ là một ván đi theo $\tau_\alpha$ và khác mọi $b_\beta$ với $\beta < \alpha$. Cho $b_\alpha$ là một ván đi theo $\rho_\alpha$ và khác mọi $a_\beta$ với $\beta \le \alpha$. Điều này làm được, vì ta chỉ phải tránh ít hơn $2^{\aleph_0}$ ván. Đặt $A = \{b_\alpha : \alpha < 2^{\aleph_0}\}$. Không có $a_\alpha$ nào thuộc $A$.

Vậy chiến lược $\tau_\alpha$ không phải là chiến lược thắng, vì I thua ván $a_\alpha$. Chiến lược $\rho_\alpha$ không phải là chiến lược thắng, vì II thua ván $b_\alpha$. Đó là tất cả các chiến lược.
:::

Chứng minh này không cho một định nghĩa nào của $A$. Nếu $\mathbf{V} = \mathbf{L}$, thì thứ tự $<_{\mathbf{L}}$ thực hiện các phép chọn, và khi đó một tập $A$ ở một tầng xạ ảnh thấp là đủ. Nếu không có giả thiết như vậy, thì $A$ phải phức tạp đến mức nào?

::: check chk:dsdt-games
1. Người chơi I thắng nếu $x_1 = x_0 + 1$. Hạng của thế rỗng là bao nhiêu? Ai thắng?
2. Cho $A \subseteq \mathcal{N}$ là một tập có một phần tử. Người chơi nào thắng $G(A)$? Hãy nêu chiến lược.
3. Ta dùng việc $A$ là tập mở ở bước nào trong chứng minh của @thm:dsdt-gale-stewart? Với tập các dãy có vô hạn bit $1$, bước này hỏng ở chỗ nào?
4. Hai người chơi một trò chơi mà mỗi ván kết thúc sau hữu hạn nước đi, nhưng không có cận nào cho độ dài. Không có ván hòa. Có phải một trong hai người có chiến lược thắng không?
:::
