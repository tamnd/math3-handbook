---
title: "Phân tích Jordan"
source: content/A11-algebraic-groups/03-jordan-decomposition-groups/index.md
source_hash: "cdaa7aec"
translator: agent
reviewed_by: ""
---

Cho $k$ đóng đại số. Một ma trận khả nghịch $g$ là tích $g = g_sg_u$ của một ma trận chéo hóa được $g_s$ và một ma trận $g_u$ với $g_u - 1$ lũy linh, và hai thừa số này giao hoán với nhau. Ma trận $u = 1 + E_{12}$ là thừa số lũy đơn của chính nó. Trong đặc số $3$ các lũy thừa của ma trận này chạy qua ba ma trận, và trong đặc số $0$ các lũy thừa đó là vô hạn điểm trên một đường thẳng (@fig:jdgr-opening).

::: figure fig:jdgr-opening {fig=a11-jdgr-opening width=0.8}
Các lũy thừa $u^m = 1 + mE_{12}$, được vẽ theo phần tử $m$ của ma trận. Bên trái: trong đặc số $3$ các lũy thừa $1$, $u$, $u^2$ tạo thành một chu trình, và $u^3 = 1$. Bên phải: trong đặc số $0$ các điểm $m \in \mathbb{Z}$ nằm trên đường thẳng $\mathbb{G}_a$, và bao đóng của chúng là cả đường thẳng.
:::

Chương này chứng minh rằng hai thừa số của một phần tử của một nhóm đại số $G \subseteq \mathrm{GL}_n$ nằm trong $G$. Hai thừa số này không phụ thuộc vào cách chọn phép nhúng, và mỗi đồng cấu giữ chúng. Vậy "nửa đơn" và "lũy đơn" là các tính chất của các phần tử của $G$. Sau đó ta nghiên cứu các nhóm mà mọi phần tử đều lũy đơn: các nhóm này giữ cố định một cờ, nên chúng lũy linh. Một nhóm giao hoán là tích của phần nửa đơn và phần lũy đơn của nhóm đó. Trong đặc số $0$ mỗi phần tử lũy đơn nằm trên một bản sao của $\mathbb{G}_a$, và trong đặc số $p$ mỗi phần tử lũy đơn có cấp hữu hạn.

## Mục tiêu

Sau chương này bạn có thể:

- tìm phần nửa đơn và phần lũy đơn của một phần tử của $\mathrm{GL}_n$ và của các nhóm con đóng của nó;
- chứng minh rằng các đồng cấu và các vi phân giữ phân tích Jordan;
- đưa một nhóm các ma trận lũy đơn về dạng tam giác trên, và chứng minh rằng nhóm đó lũy linh;
- tách một nhóm giao hoán thành $G_s \times G_u$;
- nói các phần tử lũy đơn khác nhau thế nào trong đặc số $0$ và trong đặc số $p$;
- quyết định những tập phần tử nào và những lớp liên hợp nào là đóng.

## Kiến thức cần có

Từ Chương 2 bạn cần [[linear-algebraic-group|nhóm đại số tuyến tính]], [[rational-module-algebraic-group|môđun hữu tỉ]], phép nhúng @prop:lnag-embedding, [[identity-component-algebraic-group|thành phần đơn vị]] (@thm:lnag-identity-component), ảnh của các đồng cấu (@prop:lnag-image) và [[lie-algebra-of-algebraic-group|đại số Lie]] cùng với vi phân (@thm:lnag-lie-algebra). Từ F14 bạn cần phân tích Jordan nhân tính của một ánh xạ khả nghịch (@lem:tnag-jordan), [[comodule|đối môđun]] và định lý cơ bản của đối đại số (@thm:rphf-finiteness). Từ A2 bạn cần [[jordan-chevalley-decomposition|phân tích Jordan-Chevalley]] (@thm:minp-jordan-chevalley), các [[semisimple-operator|toán tử nửa đơn]] và [[nilpotent-operator|toán tử lũy linh]], và các vectơ riêng chung (@prop:inv-common-eigenvector). Từ A6 bạn cần [[semisimple-module|môđun nửa đơn]] (@thm:ssm-equivalent) và [[schur-lemma|bổ đề Schur]] trên một trường đóng đại số (@prop:ssm-schur-closed). Từ A3 bạn cần [[unitriangular-group|nhóm tam giác đơn vị]] và [[nilpotent-group|nhóm lũy linh]].

## Quy ước

Như trong Chương 2, $k$ đóng đại số, và $p$ là số mũ đặc số của trường này, nên $p = 1$ khi $\operatorname{char} k = 0$. Mọi nhóm là nhóm đại số tuyến tính trên $k$, và $k[G]$ là vành tọa độ của $G$. Với một nhóm con đóng $H$ của $G$, ta viết $J_H$ cho iđêan của nhóm con đó. Ma trận tác động lên các vectơ cột, và $E_{ij}$ là đơn vị ma trận. Một toán tử trên một không gian hữu hạn chiều là *nửa đơn* khi toán tử đó chéo hóa được, như trong A2. Một toán tử khả nghịch $T$ là *lũy đơn* khi $T - 1$ lũy linh. Ta viết $T = T_s + T_n$ cho phân tích Jordan-Chevalley của A2, và $T = T_sT_u$ cho phân tích nhân tính của F14, với $T_u = 1 + T_s^{-1}T_n$. Trên $k[G]$, phép tịnh tiến phải là $(\rho_gf)(x) = f(xg)$, và phép tịnh tiến trái là $(\lambda_gf)(x) = f(g^{-1}x)$. Hoán tử của hai phần tử là $(x, y) = xyx^{-1}y^{-1}$.
