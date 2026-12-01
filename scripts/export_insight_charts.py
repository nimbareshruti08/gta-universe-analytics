from pathlib import Path
import pandas as pd
import plotly.express as px

DATASETS = {"characters":"gta_characters_final.csv","weapons":"gta_weapons_final.csv","missions":"gta_missions_final.csv","locations":"gta_locations_final.csv"}

def export_charts(project_root, dataset):
    project_root=Path(project_root)
    data=pd.read_csv(project_root/"data"/"processed"/DATASETS[dataset])
    out=project_root/"visualizations"
    out.mkdir(parents=True,exist_ok=True)
    charts=[]
    if dataset=="characters":
        roles=data["role"].fillna("Unknown").value_counts().rename_axis("Role").reset_index(name="Records")
        charts.append(("characters_role_distribution",px.bar(roles,x="Role",y="Records",color="Role",text="Records",title="Collected characters by role")))
        rec=data["game_appearance_count"].value_counts().sort_index().rename_axis("Game Appearances").reset_index(name="Records")
        charts.append(("characters_recurrence",px.bar(rec,x="Game Appearances",y="Records",text="Records",title="Character records by game appearances")))
        fields=["description","role","portrait_alt_text"]
        miss=pd.DataFrame({"Field":fields,"Missing Percent":[data[f].isna().mean()*100 for f in fields]})
        charts.append(("characters_metadata_gaps",px.bar(miss,x="Field",y="Missing Percent",text="Missing Percent",title="Missing character metadata",labels={"Missing Percent":"Missing records (%)"})))
        data["description_length"]=data["description"].fillna("").str.len()
        charts.append(("characters_description_length",px.histogram(data,x="description_length",nbins=25,title="Character description length",labels={"description_length":"Description characters"})))
        charts.append(("characters_name_length_by_role",px.box(data,x="role",y=data["character_name"].fillna("").str.len(),title="Character name length by role",labels={"y":"Name characters","role":"Role"})))
        appeardata=data.explode("games_appeared") if data["games_appeared"].dtype==object else data
        if "games_appeared" in data:
            appeardata=data.assign(game=data["games_appeared"].fillna("").str.split(r"\s*[,;|/]\s*")).explode("game")
            appeardata=appeardata[appeardata["game"].astype(str).str.strip().ne("")]
            game_roles=appeardata.groupby(["game","role"]).size().reset_index(name="Characters")
            charts.append(("characters_roles_by_game",px.bar(game_roles,x="game",y="Characters",color="role",barmode="stack",title="Character roles across recorded games")))
        charts.append(("characters_metadata_gaps_by_role",px.bar(data.assign(role=data["role"].fillna("Unknown")).groupby("role")["missing_metadata_count"].mean().reset_index(name="Average Missing Fields"),x="role",y="Average Missing Fields",text_auto=".1f",title="Average metadata gaps by character role")))
        charts.append(("characters_appearance_count_validation",px.histogram(data,x="appearance_count_matches",color="appearance_count_matches",title="Recorded vs calculated appearance count",labels={"appearance_count_matches":"Counts agree"})))
        charts.append(("characters_description_coverage_by_role",px.bar(data.assign(role=data["role"].fillna("Unknown"),HasDescription=data["description"].notna()).groupby("role").agg(Records=("character_name","size"),Described=("HasDescription","sum")).reset_index().assign(Coverage=lambda d:100*d["Described"]/d["Records"]),x="role",y="Coverage",text_auto=".1f",title="Description coverage by role",labels={"Coverage":"With description (%)"})))
        charts.append(("characters_top_recurrent",px.bar(data.nlargest(15,"game_appearance_count").sort_values("game_appearance_count"),x="game_appearance_count",y="character_name",orientation="h",title="Most recurrent characters",labels={"game_appearance_count":"Recorded game appearances"})))
    elif dataset=="weapons":
        counts=data["game_appearance_count"].value_counts().sort_index().rename_axis("Game Appearances").reset_index(name="Weapon Records")
        charts.append(("weapons_appearance_distribution",px.bar(counts,x="Game Appearances",y="Weapon Records",text="Weapon Records",title="Weapons by recorded game appearances")))
        data["category"]=data["category"].fillna("Missing / Unclassified")
        cat=data.groupby("category",dropna=False).agg(Weapons=("weapon_name","count"),Average=("game_appearance_count","mean")).reset_index().sort_values("Average")
        charts.append(("weapons_category_recurrence",px.bar(cat,x="Average",y="category",orientation="h",color="Weapons",text="Weapons",title="Average appearances by weapon category",labels={"Average":"Average game appearances","category":"Category"})))
        rec=data.assign(Multiple=data["game_appearance_count"]>1).groupby("category",dropna=False).agg(Weapons=("weapon_name","count"),Multiple=("Multiple","sum")).reset_index()
        rec["Multiple Percent"]=(rec["Multiple"]/rec["Weapons"]*100).round(2)
        charts.append(("weapons_multiple_game_share",px.bar(rec.sort_values("Multiple Percent"),x="Multiple Percent",y="category",orientation="h",text="Multiple Percent",title="Multiple-game share by weapon category",labels={"Multiple Percent":"Weapons appearing in multiple games (%)","category":"Category"})))
        data["category"]=data["category"].replace("Missing / Unclassified",pd.NA).fillna("Unclassified")
        charts.append(("weapons_category_distribution",px.bar(data["category"].value_counts().head(15).rename_axis("Category").reset_index(name="Weapons"),x="Weapons",y="Category",orientation="h",title="Weapon records by category")))
        charts.append(("weapons_description_coverage_by_category",px.bar(data.assign(HasDescription=data["description"].notna()).groupby("category").agg(Total=("weapon_name","size"),Described=("HasDescription","sum")).reset_index().assign(Coverage=lambda d:100*d["Described"]/d["Total"]),x="category",y="Coverage",title="Weapon description coverage by category",labels={"Coverage":"With description (%)","category":"Category"})))
        charts.append(("weapons_recurrence_groups",px.bar(data["recurrence_group"].fillna("Unspecified").value_counts().rename_axis("Recurrence group").reset_index(name="Weapons"),x="Recurrence group",y="Weapons",color="Recurrence group",title="Weapons by recurrence group")))
        charts.append(("weapons_appearance_type",px.bar(data["appearance_type"].fillna("Unspecified").value_counts().rename_axis("Appearance type").reset_index(name="Weapons"),x="Appearance type",y="Weapons",title="Weapons by recorded appearance type")))
        charts.append(("weapons_year_labels",px.histogram(data,x="year_label",color="category",title="Weapon year labels by category",labels={"year_label":"Recorded year label","category":"Category"})))
        charts.append(("weapons_category_review_status",px.bar(data["category_review"].fillna("Unspecified").value_counts().rename_axis("Review status").reset_index(name="Records"),x="Review status",y="Records",title="Weapon category review status")))
        charts.append(("weapons_description_recovery",px.bar(data["description_recovered"].fillna("Unspecified").value_counts().rename_axis("Description recovered").reset_index(name="Records"),x="Description recovered",y="Records",title="Recovered weapon descriptions")))
        charts.append(("weapons_top_recurrent",px.bar(data.nlargest(15,"game_appearance_count").sort_values("game_appearance_count"),x="game_appearance_count",y="weapon_name",orientation="h",title="Most recurrent weapons",labels={"game_appearance_count":"Recorded game appearances"})))
        charts.append(("weapons_description_length",px.histogram(data.assign(DescriptionCharacters=data["description"].fillna("").str.len()),x="DescriptionCharacters",nbins=20,title="Weapon description length")))
    elif dataset=="missions":
        data["game"]=data["game"].fillna("Not specified")
        counts=data.groupby("game").size().reset_index(name="Mission Records").sort_values("Mission Records")
        charts.append(("missions_by_game",px.bar(counts,x="Mission Records",y="game",orientation="h",text="Mission Records",title="Collected mission records by game")))
        types=data.assign(mission_type=data["mission_type"].fillna("Not specified")).groupby(["game","mission_type"],dropna=False).size().reset_index(name="Records")
        charts.append(("missions_by_type",px.bar(types,x="game",y="Records",color="mission_type",barmode="stack",title="Mission types across games",labels={"game":"Game","mission_type":"Mission type"})))
        cov=data.groupby("game").agg(Total=("mission_name","size"),With_Description=("description","count")).reset_index()
        cov["Description Coverage Percent"]=(cov["With_Description"]/cov["Total"]*100).round(2)
        charts.append(("missions_description_coverage",px.bar(cov.sort_values("Description Coverage Percent"),x="game",y="Description Coverage Percent",text="Description Coverage Percent",title="Mission description coverage by game",labels={"game":"Game","Description Coverage Percent":"Records with description (%)"})))
        charts.append(("missions_type_distribution",px.bar(data["mission_type"].fillna("Unspecified").value_counts().rename_axis("Mission type").reset_index(name="Missions"),x="Mission type",y="Missions",title="Mission records by type")))
        charts.append(("missions_missable_counts",px.bar(data["missable"].fillna("Unspecified").astype(str).value_counts().rename_axis("Missable flag").reset_index(name="Missions"),x="Missable flag",y="Missions",title="Mission records by missable flag")))
        charts.append(("missions_description_length",px.histogram(data,x="description_length",color="game",nbins=25,title="Mission description lengths by game",labels={"description_length":"Description characters"})))
        charts.append(("missions_description_category",px.bar(data["description_category"].fillna("Unspecified").value_counts().rename_axis("Description category").reset_index(name="Missions"),x="Description category",y="Missions",title="Mission description length categories")))
        giver=data["mission_giver"].fillna("Unspecified").value_counts().head(15).sort_values().rename_axis("Mission giver").reset_index(name="Missions")
        charts.append(("missions_top_givers",px.bar(giver,x="Missions",y="Mission giver",orientation="h",title="Most frequently listed mission givers")))
        charts.append(("missions_protagonists_count",px.histogram(data.assign(Protagonists=data["protagonists"].fillna("").str.split(r"\s*[,;|/]\s*").str.len()),x="Protagonists",nbins=12,title="Mission protagonist-list size")))
        charts.append(("missions_rewards_coverage",px.bar(data.assign(HasRewards=data["rewards"].notna()).groupby("game").agg(Total=("mission_name","size"),WithRewards=("HasRewards","sum")).reset_index().assign(Coverage=lambda d:100*d["WithRewards"]/d["Total"]),x="game",y="Coverage",text_auto=".1f",title="Mission reward coverage by game",labels={"game":"Game","Coverage":"With listed rewards (%)"})))
        charts.append(("missions_number_distribution",px.histogram(data,x="mission_number",color="game",nbins=25,title="Recorded mission number distribution",labels={"mission_number":"Mission number"})))
        charts.append(("missions_top_chapters",px.bar(data["chapter"].fillna("Unspecified").value_counts().head(15).sort_values().rename_axis("Chapter").reset_index(name="Missions"),x="Missions",y="Chapter",orientation="h",title="Mission records by chapter")))
        charts.append(("missions_protagonist_coverage",px.bar(data.assign(HasProtagonist=data["protagonists"].notna()).groupby("game").agg(Total=("mission_name","size"),WithProtagonist=("HasProtagonist","sum")).reset_index().assign(Coverage=lambda d:100*d["WithProtagonist"]/d["Total"]),x="game",y="Coverage",text_auto=".1f",title="Protagonist information coverage by game",labels={"Coverage":"With protagonist information (%)"})))
    elif dataset=="locations":
        data["game"]=data["game"].fillna("Not specified")
        data["location_category"]=data["location_category"].fillna("Not specified")
        counts=data.groupby("game").size().reset_index(name="Location Records").sort_values("Location Records")
        charts.append(("locations_by_game",px.bar(counts,x="Location Records",y="game",orientation="h",text="Location Records",title="Collected location records by game")))
        listing=data["listing_type"].fillna("Not specified").value_counts().rename_axis("Listing Type").reset_index(name="Records")
        charts.append(("locations_by_listing_type",px.bar(listing,x="Listing Type",y="Records",color="Listing Type",text="Records",title="Collected locations by listing type")))
        cats=data.groupby(["game","location_category"],dropna=False).size().reset_index(name="Records")
        charts.append(("locations_by_category",px.bar(cats,x="game",y="Records",color="location_category",barmode="stack",title="Recorded location categories by game",labels={"game":"Game","location_category":"Location category"})))
        charts.append(("locations_name_length",px.histogram(data,x="name_length",nbins=20,title="Location name length",labels={"name_length":"Name characters"})))
        charts.append(("locations_word_count",px.histogram(data,x="word_count",nbins=12,title="Words per location name")))
        charts.append(("locations_top_sources",px.bar(data["source_name"].fillna("Unspecified").value_counts().head(12).sort_values().rename_axis("Source").reset_index(name="Locations"),x="Locations",y="Source",orientation="h",title="Collected location records by source")))
        charts.append(("locations_profile_availability",px.bar(data.assign(HasProfile=data["profile_url"].notna()).groupby("game").agg(Total=("location_name","size"),WithProfile=("HasProfile","sum")).reset_index().assign(Coverage=lambda d:100*d["WithProfile"]/d["Total"]),x="game",y="Coverage",text_auto=".1f",title="Profile link coverage by game",labels={"Coverage":"With profile link (%)"})))
        charts.append(("locations_source_domains",px.bar(data["source_domain"].fillna("Unspecified").value_counts().head(12).rename_axis("Source domain").reset_index(name="Records"),x="Source domain",y="Records",title="Location records by source domain")))
        charts.append(("locations_card_text_coverage",px.bar(data.assign(HasCardText=data["visible_card_text"].notna()).groupby("listing_type").agg(Total=("location_name","size"),WithText=("HasCardText","sum")).reset_index().assign(Coverage=lambda d:100*d["WithText"]/d["Total"]),x="listing_type",y="Coverage",title="Visible card text coverage by listing type",labels={"listing_type":"Listing type","Coverage":"With visible text (%)"})))
        charts.append(("locations_profile_path_length",px.histogram(data,x="profile_path_length",nbins=20,title="Location profile path length",labels={"profile_path_length":"URL path characters"})))
        charts.append(("locations_category_distribution",px.bar(data["location_category"].fillna("Unspecified").value_counts().rename_axis("Category").reset_index(name="Locations"),x="Category",y="Locations",title="Recorded location categories")))
        charts.append(("locations_name_word_count_by_listing",px.box(data,x="listing_type",y="word_count",title="Location name words by listing type",labels={"listing_type":"Listing type","word_count":"Words in name"})))
    else:
        raise ValueError(f"Unsupported dataset: {dataset}")
    for name,fig in charts:
        fig.update_layout(template="plotly_dark",title_x=0.5)
        fig.write_html(out/f"{name}.html",include_plotlyjs="cdn")
    return [f"{name}.html" for name,_ in charts]
