clear;
close all;
%{
%% Import files %%
[filename1, filepath1] = uigetfile({'*.csv'}, 'Please select Measurement Data', ...
    'C:\Users\yw562\OneDrive - University of Cambridge\Data\lowt\20250211 3-13 fet');
str1 = fullfile(filepath1, filename1);

% 读取 CSV 数据，从第 165 行开始
stress_data = readmatrix(str1, 'NumHeaderLines', 164);

% 提取 Vg（第一列）和 Id_saturate（第四列）
Vg = stress_data(:, 1);
Id_saturate = stress_data(:, 4);

% 仅保留 165 行到 326 行（即前 162 行）
Vg = Vg(1:162)
Id_saturate = Id_saturate(1:162)

% 计算数据长度并分割
scan = length(Id_saturate) / 2;
Id_satuforward = Id_saturate(1:scan);
Id_satubackward = Id_saturate(scan+1:end);
%}

%{
[filename1,filepath1]=uigetfile({'*.csv'},'Please select Measurement Data', 'C:\Users\yw562\OneDrive - University of Cambridge\Data\lowt\20250211 3-13 fet');
str1=[filepath1,filename1];
stress_data=dlmread(str1,'	',1,0);
Vg=stress_data(165:end,1);
Id_saturate=stress_data(165:end,5);
m=length(Vg);

scan=m/2;
Id_satuforward=Id_saturate(1:scan);
Id_satubackward=Id_saturate(scan+1:m);
%}

%% Import files %%
[filename1, filepath1] = uigetfile({'*.csv'}, 'Please select Measurement Data', 'C:\Users\yw562\OneDrive - University of Cambridge\Data\lowt\20250209 3-4 pos');
str1 = [filepath1, filename1];

% 读取 CSV 文件，从第 165 行开始
opts = detectImportOptions(str1);
opts.DataLines = [165, 326]; % 从第 165 行读取到第 326 行

data = readmatrix(str1, opts);

Vg = data(:, 2) % 第一列 Vg
Id_saturate = data(:, 4) % 第四列 Id

m = length(Vg);
scan = m / 2;
Id_satuforward = Id_saturate(1:scan);
Id_satubackward = Id_saturate(scan+1:m);


%% Parameters %%
W=10^(-3);
L=2*10^(-5);
C_dielectric=3.63*10^(-9);
Vds=-5;


%% Calculate the saturation mobility forward%%

root_Id_satu1=sqrt(-Id_satuforward);

mu_satu1=zeros(scan-1,1);

satu_diff1=diff(root_Id_satu1);
Vg_diff1=diff(Vg);

for i=1:(scan-1)
    mu_satu1(i)=2*L/(W*C_dielectric)*(satu_diff1(i)/Vg_diff1(i))^2;
end


%% Calculate thresthold voltage forward%%

tolerance=0.05;

Vg_forward=diff(Vg(1:scan));

first_diff1=diff(satu_diff1)./Vg_forward(1:scan-2);

position1=find(Vg(1:scan)==-52);

position2=find(Vg(1:scan)==-57);



ab1=polyfit(Vg(position1:position2),root_Id_satu1(position1:position2),1);

thresthold_voltage1=-ab1(2)/ab1(1);

%% Representative mobility forward %%
mu_rep_forward=2*L/(W*C_dielectric)*ab1(1)^2;

%% Calculate I_on/I_off %%

position3=find(Vg(1:scan)==-10);


I_off1=max(Id_satuforward(1:scan));

I_on1=min(Id_satuforward(1:scan));

Ratio1=I_on1/I_off1;

%% Subthresthold Swing forward %%

logarithm_Id1=log10(-Id_satuforward);

S1=-diff(Vg(1:scan))./diff(logarithm_Id1);

S1=abs(S1);

%% Calculate the saturation mobility backward%%

root_Id_satu2=sqrt(-Id_satubackward);

mu_satu2=zeros(scan-1,1);

satu_diff2=diff(root_Id_satu2);
Vg_diff2=diff(Vg);

for i=1:(scan-1)
    mu_satu2(i)=2*L/(W*C_dielectric)*(satu_diff2(i)/Vg_diff2(i))^2;
end

%% Calculate thresthold voltage backward%%


Vg_backward=diff(Vg(scan+1:m));

first_diff2=diff(satu_diff2)./Vg_backward(1:scan-2);

position4=find(Vg(scan+1:m)==-52);

position5=find(Vg(scan+1:m)==-57);


ab2=polyfit(Vg(scan+position5:scan+position4),root_Id_satu2(position5:position4),1);

thresthold_voltage2=-ab2(2)/ab2(1);

%% Representative mobility backward %%
mu_rep_backward=2*L/(W*C_dielectric)*ab2(1)^2;


%% Calculate I_on/I_off %%

position6=find(Vg(scan+1:m)==-10);


I_off2=max(Id_satubackward(1:scan));

I_on2=min(Id_satubackward(1:scan));

Ratio2=I_on2/I_off2;

%% Subthresthold Swing backward %%

logarithm_Id2=log10(-Id_satubackward);

S2=-diff(Vg(scan+1:m))./diff(logarithm_Id2);

S2=abs(S2);

%% Saving data %%
Properties_forward=zeros(scan+1,3);

Properties_forward(2:scan+1,1)=Vg(1:scan);
Properties_forward(2:scan,2)=mu_satu1;
Properties_forward(2:scan,3)=S1;
Properties_forward(1,1)=mu_rep_forward;
Properties_forward(1,2)=thresthold_voltage1;
Properties_forward(1,3)=Ratio1;

Properties_backward=zeros(scan+1,3);

Properties_backward(2:scan+1,1)=Vg(scan+1:m);
Properties_backward(2:scan,2)=mu_satu2;
Properties_backward(2:scan,3)=S2;
Properties_backward(1,1)=mu_rep_backward;
Properties_backward(1,2)=thresthold_voltage2;
Properties_backward(1,3)=Ratio2;



%% Save data2 %%
mkdir(filepath1,'Saturated Properties');
newname1=['Saturated_properties_forward_',filename1,'.txt'];
str3=[filepath1,'Saturated Properties\',newname1];
writematrix(Properties_forward,str3)

newname2=['Saturated_properties_backward_',filename1,'.txt'];
str4=[filepath1,'Saturated Properties\',newname2];
writematrix(Properties_backward,str4)

