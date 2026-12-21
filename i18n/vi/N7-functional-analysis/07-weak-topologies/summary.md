---
title: Tóm tắt
source: content/N7-functional-analysis/07-weak-topologies/summary.md
source_hash: "c76305b8"
translator: agent
reviewed_by: ""
---

- Một dãy bị chặn trong một không gian vô hạn chiều không nhất thiết có một dãy con hội tụ theo chuẩn. Một dãy trực chuẩn dần tới $0$ khi ghép cặp với mỗi vectơ cố định (@prop:wtop-orthonormal), và các tổng của các vectơ đơn vị trong $c_0$ có các giá trị ghép cặp hội tụ tới một điểm của song đối ngẫu (@sec:wtop-examples).
- Tôpô yếu của một không gian định chuẩn là tôpô đầu của đối ngẫu của nó (@def:wtop-weak). Các dãy hội tụ yếu thì bị chặn (@prop:wtop-bounded). Trong hữu hạn chiều, tôpô yếu và tôpô chuẩn trùng nhau (@prop:wtop-finite-dim), còn trong vô hạn chiều, mặt cầu đơn vị trù mật yếu trong hình cầu đơn vị (@prop:wtop-sphere-dense).
- Một tập lồi đóng yếu khi và chỉ khi nó đóng theo chuẩn, và một giới hạn yếu là một giới hạn theo chuẩn của các tổ hợp lồi (@thm:wtop-mazur). Các hàm lồi liên tục là nửa liên tục dưới yếu, và một giới hạn yếu có thể mất chuẩn (@cor:wtop-lower-semicontinuous).
- Tôpô yếu-sao của $X^*$ là tôpô của sự hội tụ từng điểm trên $X$ (@def:wtop-weak-star). Trên $C(K)^*$, nó là sự hội tụ của các tích phân của các hàm liên tục, và ánh xạ $t \mapsto \delta_t$ là một phép đồng phôi lên ảnh của nó (@prop:wtop-dirac). Các tập cực là đóng yếu-sao và lồi (@def:wtop-polar).
- Hình cầu đơn vị đóng của một không gian đối ngẫu là compact yếu-sao, vì nó là một tập con đóng của một tích các đoạn compact (@thm:wtop-alaoglu). Với một không gian khả li, hình cầu này khả mêtric, và các dãy bị chặn có các dãy con hội tụ yếu-sao (@prop:wtop-sequential). Mỗi ánh xạ liên tục của một không gian mêtric compact có một độ đo xác suất bất biến (@prop:wtop-invariant-measure), và @alg:wtop-empirical tính các độ đo thực nghiệm của một phép quay.
- Hình cầu của $X$ trù mật yếu-sao trong hình cầu của $X^{**}$ (@thm:wtop-goldstine). Một không gian Banach là phản xạ khi và chỉ khi hình cầu đơn vị đóng của nó là compact yếu, và khi đó mỗi dãy bị chặn có một dãy con hội tụ yếu (@thm:wtop-reflexive-ball). Một hàm lồi liên tục tăng ra vô cùng có giá trị nhỏ nhất trên một tập lồi đóng của một không gian phản xạ (@prop:wtop-direct-method).
- Một tập lồi compact trong tôpô yếu hay tôpô yếu-sao là bao lồi đóng của các điểm cực biên của nó (@thm:wtop-krein-milman). Các điểm cực biên của hình cầu đối ngẫu của $C(K)$ là $\pm \delta_t$ (@prop:wtop-extreme-ck). Các hình cầu của $c_0$ và $L^1[0, 1]$ không có điểm cực biên nào, nên các không gian này không đẳng cự với không gian đối ngẫu nào (@prop:wtop-c0-not-dual). Một điểm cực biên của tập các độ đo triệt tiêu trên một đại số cho định lý Stone-Weierstrass (@thm:wtop-de-branges).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\overline{B}_X$ | hình cầu đơn vị đóng của một không gian định chuẩn $X$ | @sec:weak-topologies |
| $x_n \rightharpoonup x$ | $x_n$ dần yếu tới $x$ | @sec:wtop-weak |
| $\overline{\operatorname{conv}} A$ | bao lồi đóng của $A$ | @sec:wtop-mazur |
| $\delta_t$ | độ đo Dirac tại $t$, phiếm hàm $u \mapsto u(t)$ trên $C(K)$ | @sec:wtop-weak-star |
| $^\circ$ | tập cực $A^\circ$ của một tập $A$, trong $X^*$ | @sec:wtop-weak-star |
| $\operatorname{ext} A$ | tập các điểm cực biên của một tập lồi $A$ | @sec:wtop-krein-milman |
