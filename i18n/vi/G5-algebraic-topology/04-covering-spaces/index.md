---
title: "Không gian phủ"
source: content/G5-algebraic-topology/04-covering-spaces/index.md
source_hash: "7962e37e"
translator: agent
reviewed_by: ""
---

Chương 2 đã tìm nhóm của đường tròn bằng cách nâng mỗi vòng thành một đường trên đường thẳng thực. Đường thẳng nằm phía trên đường tròn dưới dạng một đường xoắn ốc, và phía trên mỗi cung ngắn của đường tròn nó là một chồng các bản sao của cung đó (@fig:covr-opening). Chương này nghiên cứu mọi ánh xạ thuộc loại này, các ánh xạ phủ, và nhận thấy rằng chúng là một bức tranh thứ hai của nhóm cơ bản.

::: figure fig:covr-opening {fig=g5-covr-opening width=0.85}
Đường xoắn ốc phía trên đường tròn. Cung mở $U$ của đường tròn có tạo ảnh là một chồng các cung rời nhau, mỗi cung được ánh xạ đồng phôi lên $U$. Vòng $\omega_1$ tại $x_0$ nâng thành đường từ $0$ tới $1$ trên đường xoắn ốc, và các điểm nằm trên $x_0$ là các số nguyên.
:::

Các nhóm con của $\pi_1(X)$ và các không gian phủ của $X$ tương ứng với nhau. Một không gian phủ cho nhóm con gồm các vòng có phép nâng là vòng, và số lá là chỉ số của nhóm con này. Ngược lại, với một không gian không quá kỳ quặc, mỗi nhóm con đến từ một không gian phủ, và nhóm con tầm thường cho một không gian phủ đơn liên, phủ phổ dụng. Các không gian phủ tính được các nhóm: mặt cầu phủ $\mathbb{R}P^n$ hai lần, nên $\pi_1(\mathbb{R}P^n)$ có cấp $2$. Các nhóm tìm ra các không gian phủ: các nhóm con của một nhóm tự do là các đồ thị phủ của một bó đường tròn, nên chúng tự do.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một ánh xạ có phải là ánh xạ phủ hay không, và nâng các đường, các đồng luân và các ánh xạ qua nó;
- tính nhóm con của một không gian phủ, số lá của nó và nhóm biến đổi phủ của nó;
- dùng tiêu chuẩn nâng để chứng tỏ rằng một ánh xạ nâng được, hoặc rằng nó đồng luân không;
- tìm nhóm cơ bản của một không gian quỹ đạo $Y / G$ của một không gian đơn liên, chẳng hạn $\mathbb{R}P^n$, chai Klein và các không gian thấu kính;
- dựng phủ phổ dụng từ các lớp đường, và liệt kê các không gian phủ liên thông của một không gian theo các lớp liên hợp nhóm con của nhóm của nó;
- vẽ các đồ thị phủ của một bó đường tròn, quyết định bằng phép gấp xem một từ có nằm trong một nhóm con của một nhóm tự do hay không, và đếm các nhóm con chỉ số $n$ bằng gói Go `covers`.

## Kiến thức cần có

Từ Chương 2 bạn cần nhóm cơ bản và các đồng cấu cảm sinh (@def:fgrp-induced), phép đổi điểm gốc (@thm:fgrp-basepoint) và tính bất biến đồng luân (@thm:fgrp-homotopy-invariance). Bạn cũng cần [[loop-degree|bậc của một vòng]] (@def:fgrp-loop-degree) và phép nâng các đường và các đồng luân cho $\mathbb{R} \to S^1$ (@lem:fgrp-unique-lift, @prop:fgrp-homotopy-lifting, @thm:fgrp-circle). Từ Chương 3 bạn cần các bó đường tròn và nhóm của các đồ thị (@def:svk-bouquet, @thm:svk-graph-free, @cor:svk-graph-rank). Từ G1 bạn cần [[orbit-space|các không gian quỹ đạo]] (@def:spq-orbit-space, @prop:spq-orbit-open) và [[locally-path-connected|các không gian liên thông đường địa phương]] (@def:tcon-locally-path-connected, @thm:tcon-open-path-connected). Từ A3 bạn cần [[group-action|các tác động nhóm]] (@def:act-action, @thm:act-orbit-stabilizer), chỉ số của một nhóm con (@def:cos-index) và [[normalizer|các chuẩn hóa tử]]. Bạn cũng cần các đồ thị Schreier cùng định lý Nielsen-Schreier (@prop:pres-schreier-index, @thm:pres-nielsen-schreier).
