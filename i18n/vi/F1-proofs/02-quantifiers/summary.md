---
title: Tóm tắt
source: content/F1-proofs/02-quantifiers/summary.md
source_hash: "f5ce862b"
translator: agent
reviewed_by: ""
---

- Một vị từ $P(x)$ trên một miền $D$ cho một mệnh đề $P(a)$ với mỗi đối tượng $a$ của $D$ (@def:predicate). Tập chân lý của nó gồm các đối tượng $a$ mà $P(a)$ đúng, và tập này phụ thuộc vào miền.
- Mệnh đề $\forall x \, P(x)$ đúng khi $P(a)$ đúng với mỗi $a$ thuộc miền, và $\exists x \, P(x)$ đúng khi $P(a)$ đúng với ít nhất một $a$ (@def:universal-quantifier, @def:existential-quantifier). Trên một miền hữu hạn, chúng là một chữ “và” dài và một chữ “hoặc” dài.
- Một lượng từ ràng buộc chữ của nó, và một chữ bị ràng buộc có thể đổi tên. Một điều kiện đi vào một phép kéo theo sau $\forall$, và đi vào một phép “và” sau $\exists$.
- Để chứng minh $\exists x \, P(x)$, hãy đưa ra một phần tử chứng. Để chứng minh $\forall x \, P(x)$, hãy lấy một đối tượng tùy ý và chứng minh $P$ cho nó. Một phản ví dụ là đủ để bác bỏ $\forall x \, P(x)$.
- Quy tắc đổi lượng từ: $\neg \forall x \, P(x)$ có nghĩa là $\exists x \, \neg P(x)$, và $\neg \exists x \, P(x)$ có nghĩa là $\forall x \, \neg P(x)$ (@prop:negate-forall, @prop:negate-exists). Điều kiện của một lượng từ được giữ nguyên.
- Trong các lượng từ lồng nhau, thứ tự của một $\forall$ và một $\exists$ là quan trọng. $\exists y \, \forall x \, P(x, y)$ kéo theo $\forall x \, \exists y \, P(x, y)$, còn chiều ngược lại không đúng (@prop:exists-forall-implies-forall-exists).
- Một mệnh đề lồng nhau là một trò chơi: Người hoài nghi chọn ở $\forall$ và Người chứng minh chọn ở $\exists$, và mệnh đề đúng khi Người chứng minh có một quy tắc thắng. Định nghĩa giới hạn là một trò chơi như vậy với ba nước đi.
- $\exists! \, x \, P(x)$ nói rằng có đúng một đối tượng có tính chất $P$ (@def:unique-existence). Chứng minh của nó có hai phần: sự tồn tại và tính duy nhất.
- Trong Lean, một chứng minh của `∀` là một hàm, một chứng minh của `∃` là một cặp gồm một phần tử chứng và một chứng minh, và `push Not` áp dụng quy tắc đổi lượng từ.

## Ký hiệu

| Ký hiệu | Nghĩa | Mục |
| --- | --- | --- |
| $\forall x \, P(x)$ | với mọi $x$, $P(x)$ | @sec:for-all-there-exists |
| $\exists x \, P(x)$ | tồn tại $x$ sao cho $P(x)$ | @sec:for-all-there-exists |
| $\exists! \, x \, P(x)$ | tồn tại đúng một $x$ sao cho $P(x)$ | @sec:unique-existence |
| `∀ ∃ ∃!` | các lượng từ trong Lean | @sec:quantifiers-in-lean |
