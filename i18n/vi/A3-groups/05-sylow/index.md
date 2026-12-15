---
title: Các định lý Sylow
source: content/A3-groups/05-sylow/index.md
source_hash: "5f60cf9d"
translator: agent
reviewed_by: ""
---

Các phép quay của một tứ diện đều tạo thành một nhóm cấp 12. Hãy cầm tứ diện ở một đỉnh và ở tâm của mặt đối diện. Các phép quay một phần ba vòng quanh trục này, cùng với phần tử đơn vị, tạo thành một nhóm con cấp 3. Có bốn đỉnh, nên có bốn nhóm con như vậy (@fig:syl-opening). Chúng liên hợp với nhau: một phép quay mang một đỉnh tới một đỉnh khác thì mang trục này tới trục kia.

::: figure fig:syl-opening {fig=a3-syl-opening width=0.95}
Bốn nhóm con cấp 3 trong nhóm các phép quay của một tứ diện đều, mỗi nhóm ứng với một trục đi qua một đỉnh và tâm của mặt đối diện. Mỗi nhóm được sinh bởi một chu trình độ dài 3 của ba đỉnh còn lại. Số 4 chia hết $12/3$ và có số dư 1 khi chia cho 3.
:::

Số 4 không phải là ngẫu nhiên. Trong một nhóm cấp $12 = 4 \cdot 3$, số nhóm con cấp 3 phải chia hết 4 và có số dư 1 khi chia cho 3, nên nó bằng 1 hoặc 4. Các định lý Sylow nói điều này cho mọi nhóm hữu hạn và mọi số nguyên tố. Gọi $p^k$ là lũy thừa lớn nhất của một số nguyên tố $p$ chia hết $|G|$. Khi đó $G$ có một nhóm con cấp $p^k$, và mọi nhóm con như vậy đều liên hợp với nhau. Số các nhóm con đó chia hết $|G|/p^k$ và đồng dư với 1 modulo $p$.

Chương này chứng minh ba định lý bằng các tác động của Chương 4. Định lý thứ nhất đến từ tác động của $G$ lên các tập con của nó và một hệ số nhị thức modulo $p$. Định lý thứ hai và thứ ba đến từ các điểm bất động của một $p$-nhóm, được đếm modulo $p$. Ta tìm các nhóm con Sylow của các nhóm đối xứng, các nhóm nhị diện và các nhóm ma trận, và ta dùng các phép đếm để chứng tỏ rằng không có nhóm nào cấp nhỏ hơn 60 là nhóm đơn, trừ khi cấp của nó là một số nguyên tố. Hai chương trình ngắn liệt kê các số đếm được phép và các cấp mà chúng còn để ngỏ.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các nhóm con Sylow của các nhóm nhỏ, và liệt kê các số nhóm con Sylow mà định lý thứ ba cho phép;
- chứng minh ba định lý Sylow từ các tác động nhóm;
- tìm cấp của $\mathrm{GL}_n(\mathbb{F}_p)$ và một $p$-nhóm con Sylow của nó;
- chứng minh rằng một số nhóm cấp $pq$ là cyclic;
- chứng tỏ rằng không có nhóm nào có một cấp cho trước là nhóm đơn, bằng cách đếm các nhóm con Sylow và các phần tử của chúng;
- dùng lập luận Frattini.

## Kiến thức cần có

Từ tập sách đi kèm về chứng minh, bạn cần [[binomial-coefficient|hệ số nhị thức]] (Chương 7), và [[congruence|đồng dư]] cùng với bổ đề Euclid (Chương 9). Từ A1, bạn cần [[basis|cơ sở]] và ma trận khả nghịch. Từ Chương 1 tới Chương 4, bạn cần [[subgroup|nhóm con]], [[group-index|chỉ số]], định lý Lagrange, [[general-linear-group|nhóm tuyến tính tổng quát]], [[normal-subgroup|nhóm con chuẩn tắc]], [[conjugate-element|phép liên hợp]], [[group-action|tác động]], [[orbit|quỹ đạo]] và [[stabilizer|nhóm con ổn định]], [[normalizer|chuẩn hóa tử]], [[p-group|p-nhóm]] và định lý Cauchy.
