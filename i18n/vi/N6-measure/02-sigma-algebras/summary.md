---
title: Tóm tắt
source: content/N6-measure/02-sigma-algebras/summary.md
source_hash: "43ee04c5"
translator: agent
reviewed_by: ""
---

- Một đại số tập hợp chứa $X$, phần bù của các phần tử của nó và hợp của hai phần tử; một σ-đại số còn chứa các hợp đếm được (@def:salg-algebra, @def:salg-sigma-algebra). Tập lũy thừa, các hợp của các ô của một phân hoạch, và các tập đếm được và đối đếm được là các σ-đại số (@ex:salg-examples). Các hợp hữu hạn của các khoảng $(a, b]$ tạo thành một đại số không phải là σ-đại số (@prop:salg-intervals-algebra).
- σ-đại số $\sigma(\mathcal{C})$ sinh bởi một họ là giao của mọi σ-đại số chứa họ đó (@def:salg-generated). Với một họ hữu hạn, nó gồm $2^k$ hợp của $k$ nguyên tử của họ (@prop:salg-atoms, @alg:salg-generate).
- Các tập mở sinh ra các tập Borel $\mathcal{B}(X)$ (@def:salg-borel). Trên $\mathbb{R}$, các khoảng mở sinh ra chúng, và các khoảng $(a, b]$, các nửa đường thẳng $(-\infty, x]$ và các tập đóng cũng vậy (@prop:salg-borel-generators). Trên $\mathbb{R}^n$, các hộp nhị phân sinh ra chúng (@prop:salg-dyadic).
- Một độ đo là một hàm cộng tính đếm được $\mu : \mathcal{A} \to [0, \infty]$ với $\mu(\emptyset) = 0$ (@def:salg-measure). Các ví dụ là độ đo đếm, độ đo Dirac $\delta_a$ và các tổng của khối lượng điểm (@ex:salg-measure-examples).
- Một độ đo là đơn điệu và nửa cộng tính đếm được (@prop:salg-subadditive). Nó liên tục dọc theo các dãy tăng, và dọc theo các dãy giảm khi có một tập có độ đo hữu hạn (@thm:salg-continuity); các tập $\{n, n + 1, \dots\}$ cho thấy điều kiện này là cần thiết.
- Một độ đo là đầy đủ khi các tập con của các tập không đều đo được (@def:salg-null-set, @def:salg-complete). Mọi độ đo đều có một bổ sung, là độ đo đầy đủ nhỏ nhất mở rộng nó (@thm:salg-completion).
- Một π-hệ chứa giao của hai phần tử, một hệ Dynkin chứa phần bù và các hợp đếm được rời nhau (@def:salg-pi-system, @def:salg-dynkin). Một hệ Dynkin chứa một π-hệ thì chứa σ-đại số sinh bởi π-hệ đó (@thm:salg-pi-lambda, @alg:salg-classify).
- Hai độ đo hữu hạn có cùng tổng khối lượng và bằng nhau trên một π-hệ thì bằng nhau trên σ-đại số sinh bởi π-hệ đó (@thm:salg-uniqueness), và điều tương tự đúng với các độ đo σ-hữu hạn (@prop:salg-sigma-finite-uniqueness). Một độ đo Borel trên $\mathbb{R}$ hữu hạn trên các khoảng bị chặn có các giá trị trên các tập Borel được xác định từ các giá trị trên các khoảng $(a, b]$ (@cor:salg-line).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu(.)$ | độ đo của một tập theo một độ đo | @sec:salg-measures |
| $\sigma(.)$ | σ-đại số sinh bởi một họ tập | @sec:salg-generated |
| $\mathcal{B}(.)$ | σ-đại số các tập Borel của một không gian tôpô | @sec:salg-generated |
| $\delta_{.}$ | độ đo Dirac tại một điểm | @sec:salg-measures |
