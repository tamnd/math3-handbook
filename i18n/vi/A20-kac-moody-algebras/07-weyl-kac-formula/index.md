---
title: "Công thức đặc trưng Weyl-Kac"
source: content/A20-kac-moody-algebras/07-weyl-kac-formula/index.md
source_hash: "006b5b8d"
translator: agent
reviewed_by: ""
---

Công thức đặc trưng Weyl viết đặc trưng của một môđun bất khả quy của một đại số Lie đơn thành thương của hai tổng trên nhóm Weyl. Năm 1974, Kac phát biểu rằng cùng công thức đó đúng với các môđun $L(\Lambda)$, $\Lambda \in P_+$, trên một đại số Kac-Moody đối xứng hóa được, dù bây giờ nhóm Weyl là vô hạn. Với môđun tầm thường, công thức trở thành một đồng nhất thức giữa một tích vô hạn trên các nghiệm dương và một tổng trên $W$ có ít số hạng. Chương này chứng minh công thức bằng toán tử Casimir, rồi rút ra từ nó các bội của nghiệm, định lý Gabber-Kac về các hệ thức Serre, và sự chuyên biệt hóa chính.

::: figure fig:wkch-opening {fig=a20-wkch-opening width=0.8}
Các bậc $(a, b)$ với $a + b \le 12$. Các chấm nhỏ màu xám là các nghiệm dương, mỗi chấm ứng với một nhân tử của tích. Các chấm đen là các số hạng của tổng, cùng với dấu của chúng. Các chấm đen nằm trên parabol $(a - b)^2 = a + b$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- dùng đại số $\mathcal{E}$ của các tổng hình thức, tác động của $W$ lên các tích, và tính phản đối xứng của $e^\rho R$;
- chứng minh rằng các nhân tử $L(\mu)$ của một môđun trọng cao nhất nằm trên một mặt cầu tâm $-\rho$;
- chứng minh công thức đặc trưng Weyl-Kac với $A$ đối xứng hóa được và $\Lambda \in P_+$, và suy ra rằng mọi thương khả tích của $M(\Lambda)$ là $L(\Lambda)$;
- chứng minh đồng nhất thức mẫu thức, và từ nó tính các bội của nghiệm và các bội của trọng;
- chứng minh rằng các hệ thức Serre xác định $\mathfrak{g}(A)$ với $A$ đối xứng hóa được, và rằng các hệ thức $f_i^{m_i + 1} v = 0$ xác định $L(\Lambda)$;
- tính sự chuyên biệt hóa chính của một đặc trưng dưới dạng một tích trên các nghiệm của ma trận chuyển vị;
- nói được điều gì đã biết với các ma trận không đối xứng hóa được, và những câu hỏi nào còn mở.

## Kiến thức cần có

Từ Chương 1 bạn cần các ma trận đối xứng hóa được (@def:gcmx-symmetrizable). Từ Chương 2 bạn cần đại số lớn và iđêan $\mathfrak{r}$ của nó (@thm:kmal-big-algebra), các hệ thức Serre (@thm:kmal-serre) và @prop:kmal-locally-nilpotent. Từ Chương 3 bạn cần dạng bất biến chuẩn, vectơ Weyl (@def:ivbf-weyl-vector) và giá trị của toán tử Casimir (@cor:ivbf-value). Từ Chương 4 bạn cần nhóm Weyl, độ dài của nó (@prop:rirt-length), buồng (@lem:rirt-chamber) và @lem:rirt-integrable-invariant. Từ Chương 6 bạn cần các môđun Verma (@def:ihwm-verma, @prop:ihwm-verma), các đặc trưng và các bội $[V : L(\mu)]$ (@prop:ihwm-verma-character, @lem:ihwm-local-series) và @thm:ihwm-integrable. Từ A9 bạn cần [[weyl-character-formula|công thức đặc trưng Weyl]] (@thm:wchf-character-formula) và [[weyl-denominator|mẫu thức Weyl]].
