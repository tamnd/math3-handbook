---
title: Cho cỗ máy chạy ngược
source: content/S8-patterns-rules-and-data/04-input-rule-output/04-iro-backwards.md
source_hash: "2e248b6c"
translator: agent
reviewed_by: ""
---

Kim cho một số bí mật vào cỗ máy “$\times 3$, rồi $+ 1$”, và 31 đi ra. Bạn ấy đã cho số nào vào? Để tìm ra, hãy cho cỗ máy chạy ngược. Mỗi bước phải được làm ngược lại, và bước cuối cùng được làm ngược trước tiên, như trong @fig:iro-back.

::: figure fig:iro-back {fig=s8-iro-back width=1}
Trên: cỗ máy chạy xuôi, $10 \to 30 \to 31$. Dưới: cỗ máy chạy ngược, từ phải sang trái. Làm ngược “$+ 1$” bằng cách trừ đi 1, rồi làm ngược “$\times 3$” bằng cách chia cho 3: $31 \to 30 \to 10$.
:::

Bước cuối cùng là “$+ 1$”, nên trước hết trừ đi 1: $31 - 1 = 30$. Bước trước nó là “$\times 3$”, nên sau đó chia cho 3: $30 \div 3 = 10$. Kim đã cho 10 vào. Kiểm tra: $10 \times 3 + 1 = 31$.

::: proposition prop:iro-undo (Làm ngược một cỗ máy)
Để làm ngược cỗ máy “$\times d$, rồi $+ c$”, hãy trừ đi $c$, rồi chia cho $d$. Nói chung, hãy làm ngược từng bước, và làm ngược bước cuối cùng trước tiên.
:::

::: proof (Vì sao lại như vậy)
Hãy nghĩ tới việc đi tất rồi đi giày. Khi cởi ra, bạn cởi giày trước, rồi mới cởi tất. Trong cỗ máy, bước “$+ c$” được làm sau cùng, nên nó nằm ở trên: trừ đi $c$, bạn được số đã đi ra từ bước thứ nhất. Số đó bằng $d$ lần đầu vào, nên hãy chia nó cho $d$.
:::

::: example ex:iro-back-two (Tìm đầu vào)
Cỗ máy là “$\times 4$, rồi $+ 2$”, và đầu ra là 42. Trừ đi 2: 40. Chia cho 4: 10. Đầu vào là 10. Kiểm tra: $10 \times 4 + 2 = 42$.
:::

::: example ex:iro-back-step (Bước nào?)
Các que diêm của Ben theo quy tắc $3n + 1$. Hàng hình vuông nào cần 61 que? Cho cỗ máy chạy ngược: $61 - 1 = 60$ và $60 \div 3 = 20$. Hàng 20 hình vuông cần 61 que.
:::

::: pitfall pit:iro-wrong-order (Làm ngược sai thứ tự)
Với đầu ra 31 của “$\times 3$, rồi $+ 1$”, Ben chia trước: $31 \div 3$ được 10 dư 1, và bạn ấy bị bế tắc. Bước “$+ 1$” là bước cuối cùng, nên hãy làm ngược nó trước tiên.
:::

::: check chk:iro-backwards
1. Cỗ máy là “$\times 5$, rồi $+ 3$”. Đầu ra là 48. Đầu vào là bao nhiêu?
2. Cỗ máy là “$+ 6$, rồi $\times 2$”. Đầu ra là 30. Đầu vào là bao nhiêu?
3. Đầu ra 20 có thể đi ra từ cỗ máy “$\times 3$, rồi $+ 1$” với đầu vào là một số tự nhiên không? Hãy giải thích.
:::
