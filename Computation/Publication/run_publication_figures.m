function mapping = run_publication_figures(destination)

base=fileparts(fileparts(mfilename('fullpath')));
if nargin<1,destination=fullfile(base,'Publication_Figures');end
destination=char(java.io.File(destination).getCanonicalPath());
assert(~isfolder(destination)&&~isfile(destination),'publication:ExistingDestination', ...
    'Choose a new export directory to preserve existing figures.');
mkdir(destination);
addpath(fullfile(base,'code'));
mapping=readtable(fullfile(base,'Publication','Figure_Publication_Map.csv'),'TextType','string');
assert(height(mapping)==40 && numel(unique(mapping.figure))==40,'publication:MapCount','Expected 40 unique figures.');
raw=fullfile(destination,'Scientific_Exports');
hadRoot=isappdata(groot,'WritingBaselineOutputRoot');oldRoot=[];
if hadRoot,oldRoot=getappdata(groot,'WritingBaselineOutputRoot');end
cleanup=onCleanup(@()restoreRoot(hadRoot,oldRoot));
setappdata(groot,'WritingBaselineOutputRoot',raw);
run_project('plot');
available=true(height(mapping),1);
for k=1:height(mapping)
    id=char(mapping.figure_id(k));
    if mapping.category(k)=="schematic"
        available(k)=matchesSchematic(base,id,mapping(k,:));
        if ~available(k)
            warning('publication:SchematicInput','%s omitted. Use the matching Schematic_Sources folder supplied with the manuscript.',char(mapping.figure(k)));
            continue
        end
    end
    for field=["native_source","pdf","emf"]
        target=fullfile(destination,char(mapping.(field)(k)));
        [~,~,ext]=fileparts(target);
        if mapping.category(k)=="schematic"
            source=fullfile(base,'Schematic_Sources',id,[id ext]);
        else
            generated=char(mapping.scientific_export_source(k));
            source=fullfile(raw,fileparts(generated),[id ext]);
        end
        assert(isfile(source),'publication:MissingSource','Missing figure source %s',source);
        if ~isfolder(fileparts(target)),mkdir(fileparts(target));end
        copyfile(source,target);
    end
end
mapping=mapping(available,:);
writetable(mapping,fullfile(destination,'Figure_Publication_Map.csv'));
fprintf('PUBLICATION_FIGURES_COMPLETED main=%d supplementary=%d quantitative=%d schematic=%d\n', ...
    sum(mapping.scope=="main"),sum(mapping.scope=="supplementary"), ...
    sum(mapping.category=="quantitative"),sum(mapping.category=="schematic"));
end

function restoreRoot(hadRoot,oldRoot)
if hadRoot
    setappdata(groot,'WritingBaselineOutputRoot',oldRoot);
elseif isappdata(groot,'WritingBaselineOutputRoot')
    rmappdata(groot,'WritingBaselineOutputRoot');
end
end

function ok=matchesSchematic(base,id,row)
ok=false;
for field=["native_source","pdf","emf"]
    [~,~,ext]=fileparts(char(row.(field)));
    source=fullfile(base,'Schematic_Sources',id,[id ext]);
    if ~isfile(source),return,end
    file=fopen(source,'rb');
    if file<0,return,end
    closeFile=onCleanup(@()fclose(file));
    value=core_hash(fread(file,Inf,'*uint8'));
    clear closeFile
    if ~strcmp(value,char(row.("sha256_"+field))),return,end
end
ok=true;
end
