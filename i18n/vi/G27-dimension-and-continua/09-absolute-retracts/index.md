---
title: "Co rút tuyệt đối và co rút lân cận tuyệt đối"
source: content/G27-dimension-and-continua/09-absolute-retracts/index.md
source_hash: "374c9a8a"
translator: agent
reviewed_by: ""
---

Định lý Tietze mở rộng mỗi ánh xạ từ một tập đóng của một không gian mêtric vào một khoảng. Với đường tròn $S^1$, điều này không còn đúng: ánh xạ đồng nhất của $S^1$ không có mở rộng nào lên đĩa $D^2$. Nó chỉ mở rộng được lên một lân cận của $S^1$ (@fig:anrs-opening).

::: figure fig:anrs-opening {fig=g27-anrs-opening width=0.8}
(a) Đĩa $D^2$ với đường tròn biên $S^1$ của nó. Không có ánh xạ $D^2 \to S^1$ nào là ánh xạ đồng nhất trên $S^1$. (b) Đĩa thủng $D^2 \setminus \{ 0 \}$ là một tập mở của $D^2$ chứa $S^1$. Ánh xạ xuyên tâm $x \mapsto x / |x|$ đưa mỗi điểm dọc theo tia của nó tới $S^1$, và nó mở rộng ánh xạ đồng nhất của $S^1$.
:::

Các không gian mà mọi ánh xạ vào chúng đều mở rộng được là các co rút tuyệt đối. Các không gian mà mọi ánh xạ vào chúng đều mở rộng được lên một lân cận là các co rút lân cận tuyệt đối. Các đa diện, các tập lồi và khối lập phương Hilbert là những ví dụ, còn bông tai Hawaii thì không.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh định lý mở rộng Dugundji cho các ánh xạ vào các tập lồi của không gian định chuẩn;
- chứng minh rằng một không gian là một AR khi và chỉ khi nó là một AE, và là một ANR khi và chỉ khi nó là một ANE, nhờ phép nhúng Kuratowski-Wojdysławski;
- chỉ ra rằng các tập lồi, các đa diện hữu hạn, khối lập phương Hilbert và các nón trên các ANR compact là các AR hoặc các ANR, và mỗi ANR đều co rút được địa phương;
- chứng minh định lý mở rộng đồng luân Borsuk, và chứng minh rằng mỗi ANR compact bị trội bởi một đa diện hữu hạn;
- chứng minh rằng bông tai Hawaii không phải là một ANR và nhóm cơ bản của nó không đếm được, và tính ảnh của các vòng của nó trong các nhóm tự do bằng gói Go `earring`.

## Kiến thức cần có

Từ G1, bạn cần bổ đề Urysohn và định lý Tietze (@thm:ury-urysohn, @thm:ury-tietze, @thm:ury-tietze-unbounded), bổ đề dán (@thm:tmap-pasting) và bổ đề ống (@thm:tcpt-tube). G1 cũng cho [[paracompact-space|các không gian paracompact]] và [[partition-of-unity|phân hoạch đơn vị]] (@thm:metz-stone, @thm:metz-partition), và phép nhúng một không gian khả mêtric khả li vào $[0, 1]^{\mathbb{N}}$ (@cor:metz-separable). Từ N3, bạn cần bổ đề số Lebesgue (@thm:cpt-lebesgue-number). Từ G5, bạn cần [[topological-retraction|các phép co rút]] (@def:htpy-retraction), [[contractible-space|các không gian co rút được]] (@def:htpy-contractible), [[cone-on-space|nón trên một không gian]] (@prop:htpy-cone-contractible) và [[homotopy-extension-property|tính chất mở rộng đồng luân]] (@thm:cw-hep). G5 cũng cho nhóm cơ bản của đường tròn (@thm:fgrp-circle, @cor:fgrp-no-retraction), các nhóm tự do và tổng nêm (@prop:svk-wedge), và định lý điểm bất động Brouwer (@cor:exc-brouwer). Từ Chương 2, bạn cần [[nerve-of-cover|thần kinh]] và [[canonical-map-to-nerve|ánh xạ chính tắc]] (@def:pcpt-nerve, @thm:pcpt-nerve-map).
