---
title: Tóm tắt
source: content/G4-manifolds/04-partitions-whitney/summary.md
source_hash: "ff8b58a6"
translator: agent
reviewed_by: ""
---

- Hàm $g(t) = e^{-1/t}$ khi $t > 0$, và $0$ khi $t \le 0$, là hàm trơn với mọi đạo hàm bằng $0$ tại $0$ (@lem:pou-flat). Từ nó ta có hàm bậc thang trơn $h$ (@lem:pou-step) và các hàm bướu $b_{r,R}$ trên $\mathbb{R}^n$ (@eq:pou-bump-rn). Trên một đa tạp, mỗi tập đóng $A$ nằm trong một tập mở $U$ có một hàm bướu, bằng $1$ trên $A$ và có giá nằm trong $U$ (@def:pou-bump, @prop:pou-cutoff).
- Một phân hoạch đơn vị trơn phụ thuộc một phủ mở là một họ hữu hạn địa phương các hàm trơn $\psi_\alpha \ge 0$ có tổng bằng $1$ và $\operatorname{supp} \psi_\alpha \subseteq U_\alpha$ (@def:pou-partition). Mỗi phủ mở của một đa tạp trơn đều có một phân hoạch như vậy, nhờ một dãy vét cạn compact và các hàm bướu trên các vành (@thm:pou-partition-exists).
- Phân hoạch đơn vị dán các đối tượng địa phương thành đối tượng toàn cục. Chúng mở rộng các hàm trơn từ tập đóng (@prop:pou-extension), cho các hàm vét cạn trơn (@prop:pou-exhaustion), và làm cho mỗi tập đóng là tập không điểm của một hàm trơn (@prop:pou-zero-set).
- Một tập có độ đo không trong một đa tạp là một tập có độ đo không trong mỗi bản đồ (@def:pou-measure-zero), và các ánh xạ trơn giữa các đa tạp cùng số chiều bảo toàn tính chất này (@prop:pou-measure-zero-invariant). Định lý Sard nói rằng các giá trị tới hạn của một ánh xạ trơn có độ đo không (@thm:pou-sard). Vậy hầu hết mọi giá trị là chính quy.
- Mỗi đa tạp trơn compact $n$ chiều nhúng được vào một $\mathbb{R}^N$ nào đó (@prop:pou-compact-embedding). Phép chiếu lên các siêu phẳng dọc theo hầu hết mọi hướng giữ nó là một phép nhúng cho tới $N = 2n + 1$, và giữ nó là một phép dìm cho tới $N = 2n$: đó là định lý nhúng Whitney (@thm:pou-whitney). Mặt phẳng xạ ảnh nhúng được vào $\mathbb{R}^4$ (@prop:pou-rp2-r4), và mặt Boy dìm nó vào $\mathbb{R}^3$.
- Một ánh xạ hoành với một đa tạp con $Z$ khi ảnh của vi phân của nó và không gian tiếp xúc của $Z$ sinh ra không gian tiếp xúc tại mỗi điểm của $Z$ mà ánh xạ gặp (@def:pou-transverse). Khi đó nghịch ảnh của $Z$ là một đa tạp con có cùng đối chiều (@prop:pou-transversality). Trong một họ các ánh xạ mà cả họ, xét như một ánh xạ, hoành với $Z$, hầu hết mọi phần tử của họ đều hoành với $Z$ (@prop:pou-parametric).
- Với $M$ compact và $N$ liên thông cùng số chiều, tính chẵn lẻ của số nghịch ảnh của một giá trị chính quy là như nhau với mọi giá trị chính quy. Nó không thay đổi qua đồng luân trơn (@thm:pou-mod2-degree). Đó là bậc modulo $2$ (@def:pou-mod2-degree).
- Không có phép co rút trơn nào từ $\bar{B}^n$ lên $S^{n-1}$ (@prop:pou-no-retraction). Do đó mỗi ánh xạ liên tục $\bar{B}^n \to \bar{B}^n$ có một điểm bất động, đó là định lý Brouwer (@thm:pou-brouwer).
- Mỗi đa tạp trơn có một phép tam giác phân trơn, duy nhất sai khác một phép chia nhỏ (@thm:pou-triangulation). Điều này cho các phép tam giác phân mặt mà G3 đã dùng cho định lý Gauss-Bonnet.
- Trên máy tính, một phân hoạch đơn vị trên đường tròn được dựng từ ba hàm bướu (@alg:pou-partition). Bậc của một ánh xạ của đường tròn được tìm bằng cách đếm số lần đổi dấu của một hiệu góc (@alg:pou-degree).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{supp} f$ | giá của một hàm $f$, tức là bao đóng của tập mà tại đó $f$ khác $0$ | @sec:pou-bumps |
| $f \pitchfork Z$ | ánh xạ trơn $f$ hoành với đa tạp con $Z$ | @sec:pou-transversality |
| $\deg_2 f$ | bậc modulo $2$ của một ánh xạ trơn $f$ từ một đa tạp compact tới một đa tạp liên thông cùng số chiều | @sec:pou-degree-mod-2 |
