---
title: "Nhóm đại số tuyến tính và đại số Lie của chúng"
source: content/A11-algebraic-groups/02-linear-algebraic-groups/index.md
source_hash: "e7f79f31"
translator: agent
reviewed_by: ""
---

Cho $k$ đóng đại số. Nhóm $\mathrm{SL}_2$ có thể đưa mỗi vectơ khác không của $k^2$ đến bất kỳ vectơ khác không nào khác, và nhóm này giữ cố định $0$. Vậy $k^2$ tách thành hai quỹ đạo: tập mở $k^2 \setminus \{0\}$ và điểm $0$. Các điểm $\operatorname{diag}(t, t^{-1})e_1 = (t, 0)$ của quỹ đạo lớn lấp đầy đường thẳng $y = 0$ bỏ đi gốc tọa độ, nên $0$ nằm trong bao đóng của quỹ đạo lớn (@fig:lnag-opening).

::: figure fig:lnag-opening {fig=a11-lnag-opening width=0.6}
Hai quỹ đạo của $\mathrm{SL}_2$ trên $k^2$, được vẽ trong mặt phẳng thực: tập được tô bóng $k^2 \setminus \{0\}$ và điểm $0$. Các chấm là các vectơ $\operatorname{diag}(t, t^{-1})e_1$ với $t = 1.5, 1, 0.5, 0.25$.
:::

Chương này nghiên cứu những bức tranh như vậy cho mỗi nhóm mà các đa thức xác định. Một nhóm đại số tuyến tính là một đa tạp có luật nhóm cho bởi các đa thức, và đó là một nhóm con đóng của một $\mathrm{GL}_n$ nào đó. Các quỹ đạo của nhóm là mở trong bao đóng của chúng, và các quỹ đạo có số chiều nhỏ nhất là đóng. Không gian tiếp xúc của nhóm tại $e$ là một đại số Lie có cùng số chiều với nhóm. Trong đặc số $p$, không gian tiếp xúc này có thể quá lớn đối với một giao, và Mục 2.8 dùng các lược đồ nhóm để chỉ ra lý do.

## Mục tiêu

Sau chương này bạn có thể:

- nhúng một nhóm đại số vào một $\mathrm{GL}_n$ nào đó;
- tìm thành phần đơn vị của một nhóm, và chứng minh một nhóm là liên thông;
- chứng minh rằng nhóm con sinh bởi các đường cong đi qua $e$ là đóng;
- tìm các quỹ đạo của một tác động, cùng với bao đóng và số chiều của chúng;
- tính $\operatorname{Lie}(G)$ và $\operatorname{Ad}$ cho các nhóm cổ điển;
- dùng đẳng thức $\dim G = \dim \ker \varphi + \dim \varphi(G)$;
- chỉ ra chỗ đặc số $p$ làm thay đổi đại số Lie của một giao.

## Kiến thức cần có

Từ Chương 1 bạn cần @thm:agsc-points, @thm:agsc-lie-algebra, các [[smooth-group-scheme|lược đồ nhóm trơn]] (@def:agsc-smooth) và định lý Cartier (@thm:agsc-cartier). Từ G7 bạn cần các [[irreducible-variety|đa tạp bất khả quy]] và các thành phần của chúng (@sec:avar-components), [[dimension-of-variety|số chiều]] và [[fibre-dimension-theorem|định lý về số chiều của thớ]] (@sec:vdim-fibres), và các [[constructible-set|tập xây dựng được]]. Bạn cũng cần [[zariski-tangent-space|không gian tiếp xúc]] (@sec:tspc-tangent), [[smooth-point-variety|điểm trơn]] (@sec:tspc-smooth) và [[differential-of-morphism|vi phân]] (@sec:tspc-differential). Từ F14 bạn cần [[comodule|đối môđun]] (@sec:tnag-representations) và định lý cơ bản của đối đại số (@thm:rphf-finiteness). Từ A9 bạn cần các đại số Lie cổ điển (@sec:lalg-classical) và [[adjoint-representation|biểu diễn phụ hợp]] của một đại số Lie. Từ A3 bạn cần [[group-action|tác động nhóm]], [[orbit|quỹ đạo]] và [[stabilizer|nhóm con ổn định]].

## Quy ước

Trong chương này $k$ đóng đại số, và $p$ là số mũ đặc số của trường này, nên $p = 1$ khi $\operatorname{char} k = 0$. Một đa tạp là một đa tạp tựa xạ ảnh theo G7, và một cấu xạ là một cấu xạ đa tạp. Ta viết $k[X]$ cho vành tọa độ của một đa tạp afin $X$, và $k[G] = \mathcal{O}(G)$ như trong Mục 1.9. Ma trận tác động lên các vectơ cột, $e_1, \dots, e_n$ là cơ sở chuẩn của $k^n$, và $E_{ij}$ là ma trận có phần tử $1$ tại vị trí $(i, j)$ và $0$ ở mọi vị trí khác. Với một nhóm con đóng $H$ của $G$, ta viết $J_H \subseteq k[G]$ cho iđêan của nhóm con đó, và $I_G$ là iđêan bổ sung của $k[G]$, như trong Chương 1. Trong $k[\varepsilon]$ ta có $\varepsilon^2 = 0$.
