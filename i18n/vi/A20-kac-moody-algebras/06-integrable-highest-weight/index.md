---
title: "Môđun trọng cao nhất khả tích"
source: content/A20-kac-moody-algebras/06-integrable-highest-weight/index.md
source_hash: "b56646e5"
translator: agent
reviewed_by: ""
---

Một đại số Lie đơn có chiều hữu hạn có một môđun bất khả quy có chiều hữu hạn cho mỗi trọng nguyên trội. Với một đại số Kac-Moody có chiều vô hạn, các môđun hữu ích là vô hạn chiều. Chương này nghiên cứu các môđun $L(\Lambda)$ mà trên đó mỗi $e_i$ và mỗi $f_i$ tác động lũy linh địa phương, sao cho mỗi bản sao của $\mathfrak{sl}_2$ thấy một tổng của các môđun có chiều hữu hạn. Với $A$ đối xứng hóa được, ta chứng minh tính khả quy hoàn toàn và tìm một dạng Hermite xác định dương trên mỗi môđun $L(\Lambda)$ như vậy có trọng cao nhất thực.

::: figure fig:ihwm-opening {fig=a20-ihwm-opening width=0.85}
Các trọng $\Lambda_0 + m\alpha_1 - n\delta$ của môđun $L(\Lambda_0)$ của $\widehat{\mathfrak{sl}}_2$ với $n \le 4$, tại các điểm $(m, -n)$, cùng với các bội của chúng. Các trọng lấp đầy miền dưới parabol $n = m^2$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- dựng môđun Verma $M(\Lambda)$ và thương bất khả quy $L(\Lambda)$ của nó, và chứng minh rằng các $L(\Lambda)$ là các môđun bất khả quy của phạm trù $\mathcal{O}$;
- chứng minh rằng $L(\Lambda)$ khả tích khi và chỉ khi $\Lambda$ là trọng nguyên trội, và rằng khi đó các trọng của nó bất biến dưới $W$;
- mô tả các trọng của $L(\Lambda)$ với một đại số afin bằng các trọng trội dưới $\Lambda$, các dây $\lambda - n\delta$ và paraboloit $|\lambda|^2 \le |\Lambda|^2$;
- chứng minh rằng một môđun khả tích trong $\mathcal{O}$ trên một đại số đối xứng hóa được là một tổng trực tiếp của các môđun $L(\Lambda)$;
- chứng minh rằng với $A$ đối xứng hóa được, dạng Hermite phản biến trên $L(\Lambda)$ xác định dương khi và chỉ khi $\Lambda$ là trọng nguyên trội và thực, và tính các ma trận Gram của nó;
- tính các bội trọng đầu tiên của $L(\Lambda_0)$, $L(2\Lambda_0)$ và $L(\Lambda_0 + \Lambda_1)$ của $\widehat{\mathfrak{sl}}_2$.

## Kiến thức cần có

Từ Chương 1 bạn cần các kiểu ma trận (@def:gcmx-types) và các ma trận con hữu hạn của một ma trận afin (@prop:gcmx-affine-submatrix). Từ Chương 2 bạn cần $\mathfrak{g}(A)$ (@def:kmal-kac-moody), các thành phần trọng (@lem:kmal-weight-parts), @lem:kmal-vacuum và @prop:kmal-locally-nilpotent. Từ Chương 3 bạn cần dạng chuẩn (@thm:ivbf-form) và toán tử Casimir cùng giá trị của nó (@thm:ivbf-casimir, @cor:ivbf-value, @prop:ivbf-singular). Từ Chương 4 bạn cần nhóm Weyl (@def:rirt-weyl-group), @lem:rirt-integrable-invariant và các nghiệm thực (@prop:rirt-real). Từ Chương 5 bạn cần các trọng cơ bản và mức (@prop:afla-weights). Từ A9 bạn cần các môđun của $\mathfrak{sl}_2$ (@thm:sltw-classification), định lý Poincaré, Birkhoff và Witt (@thm:pbw-theorem), [[verma-module|các môđun Verma]] (@def:hwm-verma) và [[formal-character|các đặc trưng hình thức]] (@def:wchf-formal-character). Từ A2 bạn cần [[hermitian-form|các dạng Hermite]].
