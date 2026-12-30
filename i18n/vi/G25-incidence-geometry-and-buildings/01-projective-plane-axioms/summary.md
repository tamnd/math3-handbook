---
title: "Tóm tắt"
source: content/G25-incidence-geometry-and-buildings/01-projective-plane-axioms/summary.md
source_hash: "a66f21a0"
translator: agent
reviewed_by: ""
---

- Một bộ bài với $k$ hình trên mỗi lá, trong đó hai lá bất kỳ có chung đúng một hình và không hình nào có trên mọi lá, có nhiều nhất $k^2 - k + 1$ lá. Một bộ bài đầy đủ với $k \ge 3$ là một mặt phẳng xạ ảnh cấp $k - 1$ (@prop:plax-deck).
- Lấy một hình học với ít nhất một điểm, ít nhất ba điểm trên mỗi đường thẳng và ít nhất ba đường thẳng qua mỗi điểm. Nó là một mặt phẳng xạ ảnh khi và chỉ khi đồ thị liên thuộc của nó có đường kính $3$ và chu vi vòng $6$ (@def:plax-incidence-graph, @prop:plax-graph).
- Một không gian tuyến tính hữu hạn với $v$ điểm và $b \ge 2$ đường thẳng có $b \ge v$. Dấu bằng xảy ra khi và chỉ khi không gian là một gần chùm hoặc một mặt phẳng xạ ảnh (@prop:plax-meeting, @thm:plax-de-bruijn-erdos).
- Mặt phẳng Moulton thỏa các tiên đề, và định lý Desargues sai trong đó (@thm:plax-moulton).
- Bổ sung tự do của bốn điểm là một mặt phẳng xạ ảnh vô hạn. Mỗi cấu hình khép của một bổ sung tự do nằm trong cấu hình ban đầu, nên không hình Desargues nào khép kín ở đó (@prop:plax-free-plane, @thm:plax-free, @cor:plax-free-desargues).
- Một mặt phẳng con thực sự cấp $m$ trong một mặt phẳng cấp $n$ có $n = m^2$ hoặc $n \ge m^2 + m$. Các mặt phẳng con Baer là các mặt phẳng con có $n = m^2$ (@thm:plax-bruck, @def:plax-baer).
- Một phép cộng tuyến $\ne 1$ có một trục khi và chỉ khi nó có một tâm, và cả hai là duy nhất. Nó được xác định bởi tâm, trục và ảnh của một điểm (@thm:plax-axis-centre, @prop:plax-determined).
- Các phép elation có cùng một trục, cùng với $1$, tạo thành một nhóm. Nếu có hai tâm khác nhau, thì nhóm này là nhóm abel, và mọi phần tử trừ $1$ có cấp vô hạn hoặc có cùng một cấp nguyên tố (@thm:plax-elation-group).
- Một phép cộng tuyến cấp hai có một trục và một tâm, hoặc các điểm bất động và các đường thẳng được cố định của nó tạo thành một mặt phẳng con Baer (@thm:plax-involution, @cor:plax-involution-order).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Pi$ | một mặt phẳng xạ ảnh | @sec:plax-opening |
| $PQ$ | đường thẳng qua hai điểm | @sec:plax-opening |
| $L_i$ | các đường thẳng $\{i, i+1, i+3\}$ modulo $7$ | @sec:plax-opening |
| $d(x, y)$ | khoảng cách trong đồ thị liên thuộc | @sec:plax-graph |
| $r_p$ | số đường thẳng qua $p$ | @sec:plax-linear |
| $k_L$ | số điểm trên $L$ | @sec:plax-linear |
| $F(X)$ | bổ sung tự do của $X$ | @sec:plax-free |
| $X_n$ | giai đoạn $n$ của bổ sung tự do | @sec:plax-free |
| $E$, $E_C$ | các phép elation có cùng một trục, và các phép có tâm $C$, mỗi tập cùng với $1$ | @sec:plax-central |
