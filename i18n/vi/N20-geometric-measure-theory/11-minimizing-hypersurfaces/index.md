---
title: "Tính chính quy của các siêu mặt cực tiểu hóa diện tích"
source: content/N20-geometric-measure-theory/11-minimizing-hypersurfaces/index.md
source_hash: "b78a41e6"
translator: agent
reviewed_by: ""
---

Một siêu mặt có diện tích nhỏ nhất được tìm ra dưới dạng một đối tượng yếu: một tập có chu vi hữu hạn, mà biên có thể rất hỗn loạn. Thật ra nó trơn đến mức nào? Trong mặt phẳng, một biên có điểm góc không bao giờ là biên ngắn nhất, vì một nhát cắt qua góc thì ngắn hơn. @fig:mnsr-opening cho thấy nhát cắt và độ dài mà nó tiết kiệm. Chương này tìm xem còn lại gì của lập luận này trong các số chiều cao hơn.

::: figure fig:mnsr-opening {fig=n20-mnsr-opening width=0.95}
(a) Một góc $\theta$ và một nhát cắt ở khoảng cách $t$ từ đỉnh. (b) Độ dài tiết kiệm được trên một đơn vị của $t$, theo $\theta$. Nó dương với mọi $\theta < 180°$.
:::

Kế hoạch gồm ba bước. Thứ nhất, một biên có diện tích nhỏ nhất gần phẳng trong *một* hình cầu thì trơn trong một hình cầu nhỏ hơn. Thứ hai, nếu phóng to biên tại một điểm bất kỳ, ta thấy một nón ở giới hạn, và điểm đó là trơn khi một nón như vậy là phẳng. Thứ ba, các nón trong số chiều cao quy về các nón trong số chiều thấp hơn. Vậy tập kỳ dị là nhỏ, và một con số quyết định nó nhỏ đến mức nào: số chiều đầu tiên có một nón kỳ dị với diện tích nhỏ nhất.

## Mục tiêu

Sau chương này bạn có thể:

- dùng một tập so sánh để quyết định rằng một tập cho trước không có chu vi nhỏ nhất;
- chứng minh các cận từ cả hai phía cho thể tích và chu vi của một tập cực tiểu hóa trong các hình cầu nhỏ;
- chứng minh rằng giới hạn của các tập cực tiểu hóa là một tập cực tiểu hóa, và nói những gì hội tụ;
- chuyển qua lại giữa các tập cực tiểu hóa và các nghiệm của phương trình mặt cực tiểu;
- suy ra tính chính quy từ một độ dôi nhỏ bằng định lý Allard;
- tìm các nón phóng to của một tập tại một điểm, và dùng chúng để quyết định xem điểm đó có chính quy không;
- chứng minh cận cho số chiều của tập kỳ dị bằng phép giảm số chiều Federer;
- chứng minh rằng không có nón cực tiểu hóa kỳ dị nào trong $\mathbb{R}^2$ và trong $\mathbb{R}^3$;
- nói những tập nào là tập gần cực tiểu hóa, và người ta biết gì về chúng;
- tính một đồ thị cực tiểu bằng phương pháp Newton, và kiểm tra kết quả.

## Kiến thức cần có

Từ N6: các định lý hội tụ (@thm:mct-fatou, @thm:mct-dominated). Từ N11: tính trơn của các nghiệm yếu (@thm:edg-smooth, @ex:edg-area), phương trình mặt cực tiểu (@def:eql-minimal-surface) và sự so sánh hai nghiệm (@thm:eql-comparison).

Từ Chương 1: độ đo Hausdorff và dung tích (@def:hcov-hausdorff, @prop:hcov-content-density) và các giới hạn yếu-sao (@prop:hcov-weak-limits). Từ Chương 3: diện tích của một đồ thị (@prop:arco-surfaces). Từ Chương 6: chu vi và biên rút gọn (@def:fper-perimeter, @def:fper-reduced-boundary), tính compact (@thm:fper-compactness), các bất đẳng thức đẳng chu (@cor:fper-isoperimetric, @thm:fper-relative), phép cắt bằng một hình cầu (@lem:fper-cut), và các định lý của De Giorgi và Federer (@thm:fper-degiorgi, @thm:fper-federer). Từ Chương 10: biến phân bậc nhất (@thm:vrfd-first-variation), công thức đơn điệu (@thm:vrfd-monotonicity) và định lý Allard (@thm:vrfd-allard).

“Mục 11.3” và các cách viết tương tự chỉ các mục của chương này. Ta luôn có $n \ge 2$, và $U$ là một tập con mở của $\mathbb{R}^n$. Ta viết $W \Subset U$ nếu bao đóng của $W$ là một tập con compact của $U$. Hình cầu $B(x, r)$ là mở, còn $\overline{B}(x, r)$ là đóng. Thể tích của hình cầu đơn vị của $\mathbb{R}^m$ là $\omega_m$. Chữ $C$ chỉ một hằng số hoặc một nón.
