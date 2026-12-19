---
title: Hom và phép liên hợp tensor-Hom
source: content/A6-modules/06-hom-adjunction/index.md
source_hash: "96afc53b"
translator: agent
reviewed_by: ""
---

Chương 5 đã xây dựng $M \otimes_R N$, môđun mà trong đó các ánh xạ cân bằng trở thành tuyến tính. Chương này nghiên cứu cách cơ bản còn lại để tạo một môđun từ hai môđun, đó là nhóm $\operatorname{Hom}_R(M, N)$ gồm các đồng cấu. Nhóm này thường dễ tính: $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/4, \mathbb{Z}/6)$ có hai phần tử, và $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Q}, \mathbb{Z})$ có một phần tử. Hai phép dựng được gắn với nhau bởi một quy tắc: một ánh xạ đi ra từ $M \otimes_R N$ cũng chính là một ánh xạ từ $N$ vào $\operatorname{Hom}(M, P)$. Quy tắc này cho luật thuận nghịch Frobenius đối với các môđun cảm sinh, và một chứng minh thứ hai cho việc phép lấy tích tensor là khớp phải. Các nhóm ánh xạ giữa các môđun cyclic cho một công thức tính số chiều của không gian các ma trận $X$ với $XA = BX$. @fig:hadj-opening cho thấy quy tắc này, trong trường hợp tổng quát và cho $\mathbb{Z}/4 \otimes \mathbb{Z}/6$.

::: figure fig:hadj-opening {fig=a6-hadj-opening width=0.95}
Phép liên hợp tensor-Hom. (a) Một đồng cấu $f$ đi ra từ $M \otimes_R N$ và ánh xạ $\Phi(f)$ từ $N$ đến $\operatorname{Hom}_S(M, P)$ xác định lẫn nhau: $\Phi(f)(n)$ là ánh xạ $m \mapsto f(m \otimes n)$. (b) Trường hợp $M = \mathbb{Z}/4$, $N = \mathbb{Z}/6$ và $P = \mathbb{Q}/\mathbb{Z}$ trên $\mathbb{Z}$. Cả hai nhóm ánh xạ đều là $\mathbb{Z}/2$, và ánh xạ khác không $a \otimes b \mapsto ab/2$ ứng với $b \mapsto (a \mapsto ab/2)$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tính $\operatorname{Hom}_R(R/I, N)$, các nhóm đồng cấu giữa các nhóm abel hữu hạn sinh, và các ánh xạ đi ra từ tổng và đi vào tích;
- áp dụng $\operatorname{Hom}(M, -)$ và $\operatorname{Hom}(-, N)$ cho một dãy khớp, chỉ ra chỗ tính khớp có thể không còn đúng, và kiểm tra tính xạ ảnh bằng $\operatorname{Hom}$;
- tính các môđun đối ngẫu và ánh xạ $M \to M^{**}$, và đồng nhất $M^* \otimes N$ với $\operatorname{Hom}(M, N)$ khi $M$ là xạ ảnh hữu hạn sinh;
- phát biểu, chứng minh và sử dụng phép liên hợp tensor-Hom cùng trường hợp của nó cho mở rộng vô hướng;
- dựng một môđun cảm sinh và sử dụng luật thuận nghịch Frobenius;
- tìm số chiều của không gian các ma trận $X$ với $XA = BX$ từ các nhân tử bất biến, bằng tay và bằng chương trình của chương.

## Kiến thức cần có

Từ Chương 5, bạn cần [[tensor-product-modules|tích tensor của các môđun]], tính chất phổ dụng và các quy tắc của nó (@def:tnsm-tensor-product, @thm:tnsm-universal, @prop:tnsm-bimodule, @prop:tnsm-unit, @prop:tnsm-direct-sums, @thm:tnsm-right-exact), và [[extension-of-scalars|mở rộng vô hướng]] (@def:tnsm-extension-of-scalars). Từ Chương 3, bạn cần [[projective-module|môđun xạ ảnh]] (@def:proj-projective, @thm:proj-equivalent), và từ Chương 1 và 2, bạn cần [[bimodule|song môđun]], đại số nhóm và dãy khớp (@def:lmod-bimodule, @def:lmod-group-algebra, @ex:exsq-two). Từ A4, bạn cần môđun $\operatorname{Hom}_R(M, N)$ (@prop:modh-hom-module, @prop:modh-hom-from-r, @prop:modh-hom-cyclic), tổng trực tiếp (@def:modh-direct-sum), và [[module-of-operator|môđun của toán tử]] cùng các nhân tử bất biến của nó (@def:canf-module-of-operator, @thm:canf-rational). Từ A2, bạn cần [[dual-space|không gian đối ngẫu]] và song đối ngẫu (@def:dual-space, @def:dual-basis, @thm:dual-double-dual), cùng @thm:tp-hom và @cor:tp-sylvester.
