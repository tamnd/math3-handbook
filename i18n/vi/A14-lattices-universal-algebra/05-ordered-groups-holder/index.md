---
title: "Nhóm sắp thứ tự và định lý Hölder"
source: content/A14-lattices-universal-algebra/05-ordered-groups-holder/index.md
source_hash: "084ac53b"
translator: agent
reviewed_by: ""
---

Nhóm $\mathbb{Z} \times \mathbb{Z}$ với thứ tự của từ điển là một nhóm có một thứ tự toàn phần được phép cộng bảo toàn. Nhóm này không nằm trong $\mathbb{R}$ theo một cách bảo toàn thứ tự, và @fig:ogh-opening cho thấy lý do. Chương này nghiên cứu các nhóm có một thứ tự được cả hai phép nhân bảo toàn. Chương chứng minh rằng dàn của một nhóm sắp thứ tự dàn là dàn phân phối. Trung tâm của chương là định lý Hölder. Giả sử rằng trong một nhóm sắp thứ tự, không có phần tử dương nào nhỏ vô hạn so với một phần tử dương khác. Khi đó nhóm này là nhóm abel, và nó là một nhóm con của $(\mathbb{R}, +)$ sai khác một đẳng cấu bảo toàn thứ tự. Sau đó chương xét các nhóm con lồi, các nhóm abel có một thứ tự, và các trường sắp thứ tự Archimedes.

::: figure fig:ogh-opening {fig=a14-ogh-opening width=0.85}
Bên trái: nhóm $\mathbb{Z} \times \mathbb{Z}$, với các điểm $(0, n)$, $n \ge 1$, được tô màu. Bên phải: trong thứ tự từ điển, tất cả các điểm đó đều nằm dưới $(1, 0)$. Vì vậy không có phép nhúng nào vào $\mathbb{R}$ bảo toàn thứ tự.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- dùng các nón dương để mô tả các thứ tự bộ phận trên một nhóm được cả hai phép nhân bảo toàn;
- chứng minh các đồng nhất thức của các nhóm sắp thứ tự dàn, tính phân phối của chúng, và việc chúng không có phần tử có cấp hữu hạn nào khác $1$;
- chứng minh định lý Hölder, tính phép nhúng vào $\mathbb{R}$ mà định lý cho, và chứng minh rằng phép nhúng này là duy nhất sai khác một hệ số dương;
- tìm các nhóm con lồi và các lớp Archimedes của một nhóm sắp thứ tự, và sắp thứ tự một nhóm thương theo một nhóm con chuẩn tắc lồi;
- sắp thứ tự mỗi nhóm abel không có phần tử có cấp hữu hạn nào khác $0$ qua một cơ sở của một không gian vectơ trên $\mathbb{Q}$;
- nhúng mỗi trường sắp thứ tự Archimedes vào $\mathbb{R}$, và chỉ ra rằng $\mathbb{R}(x)$ không phải là trường Archimedes.

## Kiến thức cần có

Từ A3, bạn cần [[group|nhóm]], [[subgroup|nhóm con]], [[normal-subgroup|nhóm con chuẩn tắc]], [[quotient-group|nhóm thương]] và [[cyclic-group|nhóm cyclic]] (@def:cos-cyclic, @thm:cos-subgroups-of-z). Từ F1, bạn cần [[partial-order|thứ tự bộ phận]] và [[total-order|thứ tự toàn phần]]. Từ N1, bạn cần [[complete-ordered-field|tính đầy đủ của ℝ]] (@def:reals-complete-field), [[archimedean-property|tính chất Archimedes]] (@thm:reals-archimedean) và [[ordered-field|trường sắp thứ tự]] (@def:reals-ordered-field). Mục 7 dùng một cơ sở của một không gian vectơ (@thm:fld-basis-exists) và định lý sắp thứ tự tốt (@thm:cho-well-ordering). Từ Chương 2, bạn cần các dàn phân phối (@def:mdi-distributive) và luật giản ước (@prop:mdi-cancellation).
