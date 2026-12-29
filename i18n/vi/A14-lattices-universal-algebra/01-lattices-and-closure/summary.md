---
title: "Tóm tắt"
source: content/A14-lattices-universal-algebra/01-lattices-and-closure/summary.md
source_hash: "adc29f58"
translator: agent
reviewed_by: ""
---

- Một dàn là một tập sắp thứ tự bộ phận khác rỗng trong đó hai phần tử bất kỳ có một hội $a \vee b$ và một giao $a \wedge b$ (@def:ltc-lattice). Một cách tương đương, nó là một tập có hai phép toán thỏa mãn các luật giao hoán, kết hợp và hấp thu (@thm:ltc-two-definitions).
- Trong một họ các tập đóng, giao của hai thành viên là phần giao của chúng. Hội là thành viên nhỏ nhất chứa hợp của chúng.
- Một song ánh giữa hai dàn là một đẳng cấu khi và chỉ khi nó và ánh xạ ngược của nó bảo toàn thứ tự (@prop:ltc-order-iso). Iđêan là các tập dưới đóng đối với phép hội (@def:ltc-ideal).
- Một dàn đầy đủ có hội và giao cho mỗi tập con, và có mọi hội thì có mọi giao (@prop:ltc-all-joins). Các tập lũy thừa và $[0, 1]$ là đầy đủ, còn $\mathbb{Q} \cap [0, 1]$ thì không.
- Định lý Knaster-Tarski: một ánh xạ bảo toàn thứ tự $f$ của một dàn đầy đủ có điểm bất động nhỏ nhất $\bigwedge \{x : f(x) \le x\}$. Các điểm bất động của nó tạo thành một dàn đầy đủ (@thm:ltc-knaster-tarski). Định lý Schröder-Bernstein suy ra từ đó (@prop:ltc-schroder-bernstein).
- Toán tử bao đóng và hệ tập đóng tương ứng một-một với nhau. Các tập đóng tạo thành một dàn đầy đủ với $\bigvee \mathcal{S} = C(\bigcup \mathcal{S})$ (@thm:ltc-closure-correspondence).
- Một dàn đại số là một dàn đầy đủ trong đó mỗi phần tử là hội của các phần tử compact (@def:ltc-compact). Đây là các dàn các tập đóng của các toán tử bao đóng đại số (@thm:ltc-algebraic-lattice).
- Một quan hệ giữa hai tập cho một phép đối cực. Các hợp thành của nó là các toán tử bao đóng, và hai dàn các tập đóng đối ngẫu với nhau (@thm:ltc-polarity).
- Các lát cắt của một tập sắp thứ tự bộ phận $P$ tạo thành bổ sung đầy đủ Dedekind-MacNeille của nó, một dàn đầy đủ chứa $P$ (@prop:ltc-macneille). Với $\mathbb{Q}$, đó là đường thẳng thực mở rộng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a \vee b$ | hội của a và b | @sec:ltc-two-definitions |
| $a \wedge b$ | giao của a và b | @sec:ltc-two-definitions |
| $\mathord{\downarrow} a$ | tập các $x$ với $x \le a$ | @sec:ltc-two-definitions |
| $\mathord{\uparrow} a$ | tập các $x$ với $a \le x$ | @sec:ltc-two-definitions |
| $\mathcal{I}(L)$ | dàn các iđêan của L | @sec:ltc-maps-ideals |
| $\bigvee S$ | hội của một tập con S của một dàn đầy đủ | @sec:ltc-complete |
| $\bigwedge S$ | giao của một tập con S của một dàn đầy đủ | @sec:ltc-complete |
| $\mathcal{P}(X)$ | tập các tập con của X | @sec:ltc-complete |
| $\overline{\mathbb{R}}$ | đường thẳng thực mở rộng | @sec:ltc-complete |
| $\operatorname{Sub}(G)$ | dàn các nhóm con của một nhóm G | @sec:ltc-complete |
| $\operatorname{Fix} f$ | tập các điểm bất động của một ánh xạ f | @sec:ltc-knaster-tarski |
| $K(L)$ | tập các phần tử compact của một dàn đầy đủ L | @sec:ltc-algebraic |
| $A^{\to}$ | tập các y có quan hệ với mỗi phần tử của một tập A, đối với một quan hệ R | @sec:ltc-polarities |
| $B^{\gets}$ | tập các x có quan hệ với mỗi phần tử của một tập B, đối với một quan hệ R | @sec:ltc-polarities |
| $\operatorname{DM}(P)$ | bổ sung đầy đủ Dedekind-MacNeille của P | @sec:ltc-polarities |
