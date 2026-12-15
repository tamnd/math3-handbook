---
title: Tóm tắt
source: content/N1-calculus/02-sequences/summary.md
source_hash: "4045667f"
translator: agent
reviewed_by: ""
---

- Một dãy là một hàm trên tập số tự nhiên. Các phần đuôi của nó quyết định nó có hội tụ hay không, và hữu hạn số hạng không làm thay đổi giới hạn của nó.
- $a_n \to L$ có nghĩa là: với mọi $\varepsilon > 0$ có một $N$ sao cho $\lvert a_n - L \rvert < \varepsilon$ với mọi $n \ge N$ (@def:sequence-limit). Để chứng minh $a_n \to L$ không đúng, hãy chỉ ra một $\varepsilon$ mà không $N$ nào đáp ứng được.
- Giới hạn là duy nhất (@thm:limit-unique), và một dãy hội tụ thì bị chặn (@prop:convergent-bounded).
- Giới hạn tương thích với tổng, tích, và thương khi giới hạn của mẫu khác không (@thm:limit-algebra). Các quy tắc cần giới hạn của các thành phần tồn tại.
- Giới hạn giữ bất đẳng thức không ngặt, nhưng không giữ bất đẳng thức ngặt (@prop:limit-preserves-le). Một dãy bị kẹp giữa hai dãy có cùng giới hạn thì có giới hạn đó (@thm:squeeze).
- $r^n \to 0$ với $\lvert r \rvert < 1$ (@prop:geometric-sequence-limit), $\sqrt[n]{c} \to 1$, $\sqrt[n]{n} \to 1$, và $n^k/r^n \to 0$ với $r > 1$. Bất đẳng thức Bernoulli và định lý nhị thức cho các cận.
- $a_n \to \infty$ có nghĩa là mỗi độ cao $M$ đều bị vượt qua vĩnh viễn (@def:tends-to-infinity). Một dãy không bị chặn chưa chắc dần tới vô cùng, và $\infty - \infty$ cũng như $0 \cdot \infty$ không có quy tắc nào.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lim_{n \to \infty} a_n$ | giới hạn của một dãy hội tụ | @sec:seq-limit-definition |
| $(a_n) \to L$ | dần tới, như một dãy dần tới giới hạn của nó | @sec:seq-limit-definition |
| $\infty$ | vô cùng, trong giới hạn của một dãy dần tới vô cùng; không phải là một số thực | @sec:seq-infinity |
